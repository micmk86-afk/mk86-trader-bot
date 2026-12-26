"""P10: drawdown thresholds 10-90% (entry, waiting, exit) - rule: pol50/REGULA.md, dopisek 6."""
import importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
PROGI = [10, 20, 30, 40, 50, 60, 70, 90]; YS = [10, 20, 30, 50, 70, 90]


def wejscia(c, x):
    out, sz, akt = [], c[0], False
    for i, v in enumerate(c):
        if v >= sz:
            sz, akt = v, False
        elif not akt and v <= (1 - x / 100) * sz:
            akt = True; out.append((i, sz))
    return out


def main():
    W = {}
    dane = {}
    for g, syms in t.GRUPY.items():
        for sname in syms.split() + (["WIG"] if g == "indeksy" else []):
            try:
                dane.setdefault(g, []).append(t.seria(sname))
            except Exception:
                pass
    for g, lista in dane.items():
        W[g] = {}
        for x in PROGI:
            ev = []
            for c, rok in lista:
                los = {lat: st.fmean(c[m + lat * rok] / c[m] - 1 for m in range(0, len(c) - lat * rok, max(1, rok // 12))) for lat in (1, 3, 5) if len(c) > lat * rok + 12}
                for i, sz in wejscia(c, x):
                    j = next((m for m in range(i, len(c)) if c[m] >= sz), None)
                    e = {"dalej": min(c[i:j] if j else c[i:]) / c[i] - 1, "wrocil": j is not None, "czas": ((j - i) * 252 // rok) if j else None}
                    for lat in (1, 3, 5):
                        if i + lat * rok < len(c) and lat in los:
                            e[lat] = (c[i + lat * rok] / c[i] - 1, los[lat])
                    if i + 3 * rok < len(c):
                        sc = {}
                        for y in YS:
                            k = next((m for m in range(i, i + 3 * rok + 1) if c[m] >= c[i] * (1 + y / 100)), None)
                            sc[y] = y / 100 if k is not None else c[i + 3 * rok] / c[i] - 1
                        e["sprzedaz"] = sc
                    ev.append(e)
            if not ev:
                continue
            r = {"wejsc": len(ev), "dalszy_spadek_mediana_proc": round(100 * st.median(e["dalej"] for e in ev), 1),
                 "wrocilo_do_szczytu_proc": round(100 * sum(e["wrocil"] for e in ev) / len(ev), 0),
                 "czas_powrotu_mediana_sesji": st.median([e["czas"] for e in ev if e["czas"] is not None]) if any(e["czas"] is not None for e in ev) else None}
            for lat in (1, 3, 5):
                xs = [e[lat] for e in ev if lat in e]
                if xs:
                    r["%dl" % lat] = {"n": len(xs), "srednio": round(100 * st.fmean(a for a, _ in xs), 1), "dowolny": round(100 * st.fmean(b for _, b in xs), 1),
                                      "przewaga_med": round(100 * st.median(a - b for a, b in xs), 1), "na_plus": round(100 * sum(a > 0 for a, _ in xs) / len(xs), 0)}
            z3 = r.get("3l")
            r["wejscie_zaliczone"] = bool(z3) and z3["srednio"] > z3["dowolny"] and z3["przewaga_med"] > 0 and z3["na_plus"] >= 60
            sp = [e for e in ev if "sprzedaz" in e and 3 in e]
            if len(sp) >= 3:
                hold = [e[3][0] for e in sp]
                r["sprzedaz"] = {"trzymaj_3l_srednio": round(100 * st.fmean(hold), 1)}
                for y in YS:
                    d = [e["sprzedaz"][y] - e[3][0] for e in sp]
                    sd = st.pstdev(d) or 1e-9
                    tt = st.fmean(d) / (sd / math.sqrt(len(d)))
                    r["sprzedaz"]["+%d" % y] = {"srednio": round(100 * st.fmean(e["sprzedaz"][y] for e in sp), 1), "t": round(tt, 2), "lepszy": tt > 2.9}
            W[g][str(x)] = r
            print(g, x, json.dumps(r))
    json.dump(W, open(os.path.join(HERE, "p10_wynik.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
