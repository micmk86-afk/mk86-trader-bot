"""Test 4 (zywnosc/REGULA.md dopisek): buy at end of worst month, sell at end of next best month. Description only."""
import datetime as dt, importlib.util, json, math, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
_s = importlib.util.spec_from_file_location("zt", os.path.join(HERE, "test.py")); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
K = T.KOSZT


def main():
    tab = json.load(open(os.path.join(HERE, "wynik.json")))["tabela"]
    out, wszystkie = {}, {"historia": [], "sejf": []}
    for s, t in tab.items():
        ser = dict(((d.year, d.month), x) for d, x in T.miesieczne(s))
        Z = min(t, key=lambda m: t[m]["sr_proc"]); D = max(t, key=lambda m: t[m]["sr_proc"]); Z, D = int(Z), int(D)
        dl = (D - Z) % 12 or 12                          # months held: Z+1 .. D
        tr = {"historia": [], "sejf": []}
        for rok in range(2006, 2027):
            mies = [((rok * 12 + Z - 1 + k) // 12, (rok * 12 + Z - 1 + k) % 12 + 1) for k in range(1, dl + 1)]
            if mies[-1] > (2026, 12) or not all(m in ser for m in mies):
                continue
            r = (1 - K) ** 2 * math.prod(1 + ser[m] for m in mies) - 1
            (tr["sejf"] if dt.date(*mies[0], 1) >= T.SEJF else tr["historia"]).append(r)
        out[s] = {"nazwa": T.INSTR[s], "kup_po": T.MIES[Z - 1], "sprzedaj_po": T.MIES[D - 1], "miesiecy": dl}
        for k in tr:
            if tr[k]:
                out[s][k] = {"transakcji": len(tr[k]), "sredni_proc": round(100 * st.fmean(tr[k]), 1),
                             "zyskownych_proc": round(100 * sum(x > 0 for x in tr[k]) / len(tr[k]))}
                wszystkie[k] += tr[k]
    razem = {k: {"transakcji": len(v), "sredni_proc": round(100 * st.fmean(v), 1), "zyskownych_proc": round(100 * sum(x > 0 for x in v) / len(v))}
             for k, v in wszystkie.items() if v}
    json.dump({"instrumenty": out, "razem": razem}, open(os.path.join(HERE, "wynik4.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(razem, ensure_ascii=False))
    for s, o in out.items():
        print("%-28s kup po %-4s sprzedaj po %-4s (%2d m) | hist %s | sejf %s" % (o["nazwa"], o["kup_po"], o["sprzedaj_po"], o["miesiecy"],
              o.get("historia"), o.get("sejf")))


if __name__ == "__main__":
    main()
