"""Szacowany prawdziwy spread (pomysł 6) ze świec 5-minutowych, metodą Abdiego i Ranaldo (2017, Review of
Financial Studies): spread² ≈ 4·E[(c_t − η_t)(c_t − η_{t+1})], gdzie c to log zamknięcia, η to log środka
(maks+min)/2. Yahoo nie daje darmowo cen kupna/sprzedaży, a ta metoda działa na tym, co zbieramy.

Bot zakłada 0,02% za stronę (spread 0,04% w obie strony). Szacunek mówi, czy to za mało.
python3 spread/spread.py [--druk]   → spread/wynik.json
"""
import json, math, os, statistics as st, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
PLIK = os.path.join(HERE, "spread", "wynik.json")
ZALOZONY = 0.0004   # spread in both directions assumed by the bot (0.02% a side)


def dzienny(bs):
    """Abdi–Ranaldo spread for one session of 5-minute bars (fraction of price), or None."""
    if len(bs) < 20:
        return None
    s = []
    for a, b in zip(bs, bs[1:]):
        c = math.log(a[4]); e0 = math.log((a[2] + a[3]) / 2); e1 = math.log((b[2] + b[3]) / 2)
        s.append((c - e0) * (c - e1))
    v = 4 * st.fmean(s)
    return math.sqrt(v) if v > 0 else 0.0


def policz(sesje=None, ostatnie=20):
    import statystyki_spolek as ss, paper
    sesje = sesje if sesje is not None else ss.all_sessions()
    out = {}
    for sym in paper.WATCHLIST:
        dni = sorted(sesje.get(sym, {}))[-ostatnie:]
        xs = [x for x in (dzienny(sesje[sym][d]) for d in dni) if x is not None]
        if xs:
            out[sym] = round(st.median(xs), 6)
    return {"sesji": ostatnie, "zalozony": ZALOZONY, "spolki": out,
            "mediana": round(st.median(out.values()), 6) if out else None}


def raport(w):
    if not w.get("spolki"):
        return "💵 Spread: brak danych"
    naj = sorted(w["spolki"].items(), key=lambda x: -x[1])[:3]
    f = lambda x: ("%.3f%%" % (100 * x)).replace(".", ",")
    ocena = ("w granicach założenia" if w["mediana"] <= w["zalozony"] * 1.25 else
             "<b>wyższy niż zakłada bot</b> – wyniki na papierze są trochę za dobre")
    return ("💵 <b>Szacowany spread</b> (świece 5-min, ostatnie %d sesji): mediana %s w obie strony, bot zakłada %s → %s. "
            "Najszersze: %s." % (w["sesji"], f(w["mediana"]), f(w["zalozony"]), ocena,
                                 ", ".join("%s %s" % (s, f(x)) for s, x in naj)))


if __name__ == "__main__":
    w = policz()
    json.dump(w, open(PLIK, "w"), indent=1)
    if "--druk" in sys.argv:
        print(raport(w))
