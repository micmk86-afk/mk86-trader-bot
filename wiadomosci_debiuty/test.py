"""Why IPOs fell or rose: SEC events in the first year vs what came after. Rule: wiadomosci_debiuty/REGULA.md.
python3 wiadomosci_debiuty/test.py [--oficjalnie]   Information, not investment advice.
"""
import concurrent.futures as cf, csv, datetime as dt, importlib.util, json, math, os, statistics as st, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import koszty, sejf, wiadomosci as W

_s = importlib.util.spec_from_file_location("deb", os.path.join(HERE, "..", "debiuty", "test.py"))
deb = importlib.util.module_from_spec(_s); _s.loader.exec_module(deb)
K = koszty.strona("USD", "akcje")


def welch(a, b):
    if len(a) < 3 or len(b) < 3:
        return None
    ma, mb = st.fmean(a), st.fmean(b)
    t = (ma - mb) / math.sqrt(st.variance(a) / len(a) + st.variance(b) / len(b))
    return {"z_zdarzeniem": len(a), "bez": len(b), "srednio_z_proc": round(100 * ma, 1), "srednio_bez_proc": round(100 * mb, 1),
            "roznica_proc": round(100 * (ma - mb), 1), "t": round(t, 2), "przechodzi": t < -2.9}


def main(oficjalnie=False):
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, "..", "debiuty5", "tabela.csv"))) if r["rynek"] == "USA"]
    spy = deb.wykres("SPY")["ser"]

    def jedna(r):
        try:
            c = W.cik(r["ticker"])
            d0 = dt.date.fromisoformat(r["debiut"])
            lista = W.zgloszenia(c, d0) if c else []
        except Exception:
            return None
        time.sleep(0.15)
        return r, W.zdarzenia(lista, d0 + dt.timedelta(days=5), d0 + dt.timedelta(days=365)), W.zdarzenia(lista, d0 + dt.timedelta(days=5), dt.date(2026, 12, 31))

    W.cik("AAPL")
    with cf.ThreadPoolExecutor(4) as ex:
        dane = [x for x in ex.map(jedna, rows) if x]
    # outcome after year 1
    dlugie = [(r, z1) for r, z1, _ in dane if int(r["sesji"]) >= 300]
    with cf.ThreadPoolExecutor(8) as ex:
        ser = dict(zip([r["ticker"] for r, _ in dlugie], ex.map(lambda rz: deb.wykres(rz[0]["ticker"]), dlugie)))
    wyn = []
    for r, z1 in dlugie:
        w = ser.get(r["ticker"])
        if not w or len(w["ser"]) < 253:
            continue
        d252, c252 = w["ser"][252]; dk, ck = w["ser"][-1]
        i0, i1 = deb.cena_w(spy, d252), deb.cena_w(spy, dk)
        if i0 and i1:
            wyn.append((z1, (1 - K) ** 2 * ck / c252 - 1 - (i1 / i0 - 1)))
    testy = {k: welch([x for z, x in wyn if z[k]], [x for z, x in wyn if not z[k]]) for k in "ROG"}
    # description by outcome group, events over the whole life
    grupy = {"przegrani (≤ −90%)": lambda p: p <= -90, "środek": lambda p: -90 < p <= 0, "zwycięzcy (> 0%)": lambda p: p > 0}
    opis = {}
    for g, f in grupy.items():
        G = [(r, zc) for r, _, zc in dane if f(float(r["wynik_proc"]))]
        if G:
            opis[g] = {"spolek": len(G), **{k: round(100 * sum(1 for _, zc in G if zc[k]) / len(G)) for k in "ROGU"},
                       "srednio_emisji": round(st.fmean(len(zc["R"]) for _, zc in G), 1)}
    dane.sort(key=lambda x: -float(x[0]["wynik_proc"]))
    def wiersz(r, zc):
        return {"ticker": r["ticker"], "nazwa": r["nazwa"][:40], "branza": r["branza"][:40], "wynik_proc": float(r["wynik_proc"]),
                **{k: len(zc[k]) for k in "ROGU"}}
    przyklady = {"zwyciezcy": [wiersz(r, zc) for r, _, zc in dane[:10]], "przegrani": [wiersz(r, zc) for r, _, zc in dane[-10:]]}
    out = {"spolek_z_danymi_sec": len(dane), "do_testu": len(wyn), "testy": testy, "opis": opis, "przyklady": przyklady}
    json.dump(out, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
    if oficjalnie:
        sejf.otworz("wiadomosci_debiuty: zdarzenia SEC w 1. roku a wynik później", "wiadomosci_debiuty/REGULA.md", [dt.date(2022, 1, 1)], [0])


if __name__ == "__main__":
    main("--oficjalnie" in sys.argv)
