"""Six groups: monthly seasonality + buy after worst / sell after best. Rule: sezon_grupy2/REGULA.md. Information, not advice.
python3 sezon_grupy/test.py [--oficjalnie]"""
import datetime as dt, importlib.util, json, math, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import sejf
_s = importlib.util.spec_from_file_location("zt", os.path.join(HERE, "..", "zywnosc", "test.py")); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
GRUPY = {
    "ubrania i buty": {"LULU": "Lululemon", "RL": "Ralph Lauren", "PVH": "PVH (Calvin Klein, Tommy)", "TPR": "Tapestry (torebki)", "UAA": "Under Armour",
                       "VFC": "VF Corp (The North Face)", "PUM.DE": "Puma", "LEVI": "Levi's", "COLM": "Columbia", "BRBY.L": "Burberry",
                       "ABF.L": "Primark (ABF)", "CT=F": "bawełna"},
    "medycyna": {"LLY": "Eli Lilly", "MRK": "Merck", "ABBV": "AbbVie", "NVO": "Novo Nordisk", "AZN": "AstraZeneca", "NVS": "Novartis",
                 "ROG.SW": "Roche", "BMY": "Bristol-Myers", "AMGN": "Amgen", "GSK": "GSK", "SNY": "Sanofi", "MCK": "McKesson",
                 "BDX": "Becton Dickinson", "MMM": "3M (opatrunki)", "NEU.WA": "Neuca"},
    "owoce i warzywa": {"LMNR": "Limoneira (cytryny)", "ALCO": "Alico (pomarańcze)", "SENEA": "Seneca (warzywa w puszkach)", "BON.PA": "Bonduelle",
                        "GREEN.BR": "Greenyard", "HAIN": "Hain Celestial", "CAG": "Conagra", "CPB": "Campbell's", "SJM": "J.M. Smucker (dżemy)"},
}
INSTR = {k: v for g in GRUPY.values() for k, v in g.items()}
GRUPA = {k: g for g, d in GRUPY.items() for k in d}
K, SEJF = 0.006, dt.date(2024, 1, 1)


def main(oficjalnie=False):
    spy = dict(((d.year, d.month), x) for d, x in T.miesieczne("SPY"))
    dane, tab, testy = {}, {}, []
    for s in INSTR:
        try:
            dane[s] = dict(((d.year, d.month), x) for d, x in T.miesieczne(s))
        except Exception as e:
            print("brak", s, e); continue
        tab[s] = {}
        for m in range(1, 13):
            a = [x for (y, mm), x in dane[s].items() if mm == m and dt.date(y, mm, 1) < SEJF]
            if len(a) >= 5:
                t = T.tstat(a)
                tab[s][m] = {"n": len(a), "sr_proc": round(100 * st.fmean(a), 2), "na_plusie_proc": round(100 * sum(x > 0 for x in a) / len(a)), "t": round(t, 2)}
                testy.append((T.p_z_t(t, len(a)), s, m))
    testy.sort(); M = len(testy); istotne = []
    for i, (p, s, m) in enumerate(testy):
        if p > 0.05 / (M - i):
            break
        istotne.append({"instrument": INSTR[s], "miesiac": T.MIES[m - 1], "p": round(p, 5), **tab[s][m]})
    powt, w_all, n_all, okna, wszystkie = {}, 0, 0, {}, {"historia": [], "sejf": [], "spy_historia": [], "spy_sejf": []}
    for s, t in tab.items():
        rk = sorted(t, key=lambda m: -t[m]["sr_proc"]); dobre, zle = rk[:3], rk[-3:]
        if len(rk) < 12:
            print("za krótka historia", s); continue
        w = n = 0
        for rok in (2024, 2025, 2026):
            for a in dobre:
                for b in zle:
                    if (rok, a) in dane[s] and (rok, b) in dane[s]:
                        n += 1; w += dane[s][(rok, a)] > dane[s][(rok, b)]
        powt[s] = round(100 * w / n) if n else None; w_all += w; n_all += n
        Z, D = rk[-1], rk[0]; dl = (D - Z) % 12 or 12
        lata = []
        for rok in range(2006, 2027):
            mies = [((rok * 12 + Z - 1 + k) // 12, (rok * 12 + Z - 1 + k) % 12 + 1) for k in range(1, dl + 1)]
            if mies[-1] > (2026, 12) or not all(m in dane[s] for m in mies):
                continue
            r = (1 - K) ** 2 * math.prod(1 + dane[s][m] for m in mies) - 1
            rs = math.prod(1 + spy.get(m, 0) for m in mies) - 1
            gdzie = "sejf" if dt.date(*mies[0], 1) >= SEJF else "historia"
            wszystkie[gdzie].append(r); wszystkie["spy_" + gdzie].append(rs)
            lata.append((mies[0][0], round(100 * r, 1), round(100 * rs, 1)))
        okna[s] = {"nazwa": INSTR[s], "kup_po": T.MIES[Z - 1], "sprzedaj_po": T.MIES[D - 1], "miesiecy": dl, "lata": lata}
    po_grupach = {}
    for g in GRUPY:
        w = {"sejf": [], "spy_sejf": [], "historia": []}
        for s2, o in okna.items():
            if GRUPA[s2] != g:
                continue
            for y, r, p in o["lata"]:
                if y >= 2024:
                    w["sejf"].append(r); w["spy_sejf"].append(p)
                else:
                    w["historia"].append(r)
        po_grupach[g] = {k: {"transakcji": len(v), "sredni_proc": round(st.fmean(v), 1), "zyskownych_proc": round(100 * sum(x > 0 for x in v) / len(v))}
                         for k, v in w.items() if v}
    razem = {k: {"transakcji": len(v), "sredni_proc": round(100 * st.fmean(v), 1), "zyskownych_proc": round(100 * sum(x > 0 for x in v) / len(v))}
             for k, v in wszystkie.items() if v}
    out = {"instrumenty": INSTR, "testow": M, "istotne_po_holmie": istotne, "tabela": tab, "sejf_powtarzalnosc": powt,
           "sejf_razem_dobry_lepszy_proc": round(100 * w_all / n_all) if n_all else None, "okna": okna, "razem": razem, "po_grupach": po_grupach, "grupa": GRUPA}
    json.dump(out, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: out[k] for k in ("testow", "istotne_po_holmie", "sejf_razem_dobry_lepszy_proc", "razem", "po_grupach")}, ensure_ascii=False, indent=1))
    for s, o in okna.items():
        v = [r for _, r, _ in o["lata"]]
        print("%-28s kup po %s sprzedaj po %s (%d m): lat %d, na plusie %d, średnio %+.1f%% | %s" % (o["nazwa"], o["kup_po"], o["sprzedaj_po"], o["miesiecy"], len(v), sum(x > 0 for x in v), st.fmean(v) if v else 0, o["lata"][-3:]))
    if oficjalnie:
        sejf.otworz("sezon_grupy2: rozszerzenie ubrania, medycyna, owoce i warzywa", "sezon_grupy2/REGULA.md", [dt.date(2006, 1, 1)], [0])


if __name__ == "__main__":
    main("--oficjalnie" in sys.argv)
