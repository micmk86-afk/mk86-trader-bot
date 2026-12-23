"""Symulacja planu IKE na 5 lat (pomysł 9): 500 zł co miesiąc przez 60 miesięcy, losowane 3-miesięczne kawałki
prawdziwej historii od 2008 (ceny dzienne, jak w test.py; obligacje USA w zł jako zastępstwo TBSP, wariant d).

Dla każdego podziału: szansa, że portfel (jak fundusz) spadnie kiedyś > 10% od szczytu; szansa, że na koniec
któregoś miesiąca konto pokaże stratę > 10% wobec wpłat; wynik na koniec (mediana, zły 1 na 10, dobry 1 na 10).
python3 ike_historia/symulacja.py → ike_historia/symulacja.txt
"""
import importlib.util, os, random, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ike_t", os.path.join(HERE, "test.py"))
t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
DNI, BLOK, SCIEZEK, WPLATA = 1260, 63, 5000, 500.0


def zwroty(nav):
    return [b[1] / a[1] - 1 for a, b in zip(nav, nav[1:])]


def symuluj(r, seed=3):
    rnd = random.Random(seed)
    nad10 = strata10 = 0
    konce = []
    for _ in range(SCIEZEK):
        path = []
        while len(path) < DNI:
            s = rnd.randrange(0, len(r) - BLOK)
            path += r[s:s + BLOK]
        nav = peak = 1.0; dd = 0.0; jednostki = wplacone = 0.0; strata = False
        for i, x in enumerate(path[:DNI]):
            if i % 21 == 0:   # monthly deposit at the start of each 21-session month
                jednostki += WPLATA / nav; wplacone += WPLATA
            nav *= 1 + x; peak = max(peak, nav); dd = min(dd, nav / peak - 1)
            if i % 21 == 20 and jednostki * nav < 0.9 * wplacone:
                strata = True
        nad10 += dd < -0.10; strata10 += strata
        konce.append(jednostki * nav)
    konce.sort()
    return {"nad10": nad10 / SCIEZEK, "strata10": strata10 / SCIEZEK, "wplacone": WPLATA * 60,
            "mediana": konce[len(konce) // 2], "zly": konce[len(konce) // 10], "dobry": konce[9 * len(konce) // 10]}


def main():
    acwi, xeon, ief, usd, eur = t.hist("ACWI"), t.hist("XEON.DE"), t.hist("IEF"), t.hist("PLN=X"), t.hist("EURPLN=X")
    start = max(min(acwi), min(xeon), min(usd), min(eur))
    days = sorted(d for d in set(acwi) | set(xeon) | set(eur) if d >= start and d.weekday() < 5)
    A, X, I, U, R = (t.ffill(s, days) for s in (acwi, xeon, ief, usd, eur))
    eq = {d: A[d] * U[d] for d in days}
    legs = {"VWCE": eq, "TBSP": {d: I[d] * U[d] for d in days}, "XEON": {d: X[d] * R[d] for d in days},
            "EDO": {d: 1.05 ** ((d - days[0]).days / 365.25) for d in days},
            "TBSP_bez_waluty": I, "XEON_bez_waluty": X}
    portfele = [("25/35/40 (obecny)", {"VWCE": .25, "TBSP": .35, "XEON": .40}),
                ("25/35/40, obligacje i gotówka bez ryzyka walutowego (bliżej prawdziwego TBSP)",
                 {"VWCE": .25, "TBSP_bez_waluty": .35, "XEON_bez_waluty": .40}),
                ("25/35/40 NAJBLIŻEJ PRAWDY: TBSP bez waluty, XEON w zł (euro)",
                 {"VWCE": .25, "TBSP_bez_waluty": .35, "XEON": .40}),
                ("20 VWCE / 80 EDO", {"VWCE": .20, "EDO": .80}),
                ("25 VWCE / 75 EDO", {"VWCE": .25, "EDO": .75})]
    zl = lambda x: ("%.0f zł" % x).replace(",", " ")
    L = ["Historia %s – %s, %d ścieżek po 5 lat, wpłaty 500 zł/mies. (razem 30 000 zł)" % (days[0], days[-1], SCIEZEK), ""]
    for nazwa, w in portfele:
        s = symuluj(zwroty(t.run(w, legs, days, "m")))
        L.append("%s: spadek > 10%% od szczytu: %.0f%%; konto kiedyś > 10%% poniżej wpłat: %.0f%%; na koniec: "
                 "mediana %s, zły 1 na 10 %s, dobry 1 na 10 %s" % (nazwa, 100 * s["nad10"], 100 * s["strata10"],
                                                                 zl(s["mediana"]), zl(s["zly"]), zl(s["dobry"])))
    L += ["", "EDO założone na 5% rocznie bez spadków (oprocentowanie zależy od inflacji; przy wcześniejszym wykupie "
          "jest opłata). Obligacje USA w zł zastępują TBSP przed 2022 r. Historia nie gwarantuje przyszłości."]
    open(os.path.join(HERE, "symulacja.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
