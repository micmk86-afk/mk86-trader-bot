"""P11: protection after buying into a drawdown (rule: pol50/REGULA.md, dopisek 7)."""
import importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
s2 = importlib.util.spec_from_file_location("p10", os.path.join(HERE, "test10.py")); p10 = importlib.util.module_from_spec(s2); s2.loader.exec_module(p10)


def warianty(c, i, rok):
    H = 3 * rok; e = c[i]; hold = c[i + H] / e - 1; out = {"trzymaj": hold}
    for nazwa, sl in (("stop15", 0.15), ("stop25", 0.25)):
        k = next((m for m in range(i, i + H + 1) if c[m] <= e * (1 - sl)), None)
        out[nazwa] = (c[k] / e - 1) if k is not None else hold
    dno, k = e, None
    for m in range(i, i + H + 1):
        dno = min(dno, c[m])
        if c[m] >= dno * 1.10:
            k = m; break
    out["odbicie10"] = (c[min(k + H, len(c) - 1)] / c[k] - 1) if k is not None and k + H < len(c) else (None if k is not None else 0.0)
    return out


W = {}
for g, syms in t.GRUPY.items():
    lista = []
    for sn in syms.split() + (["WIG"] if g == "indeksy" else []):
        try:
            lista.append(t.seria(sn))
        except Exception:
            pass
    ev = []
    for c, rok in lista:
        for x in (20, 30, 50):
            for i, _ in p10.wejscia(c, x):
                if i + 3 * rok < len(c):
                    ev.append(warianty(c, i, rok))
    r = {"wejsc": len(ev), "trzymaj_srednio_proc": round(100 * st.fmean(e["trzymaj"] for e in ev), 1)}
    for v in ("stop15", "stop25", "odbicie10"):
        pary = [(e[v], e["trzymaj"]) for e in ev if e[v] is not None]
        d = [a - b for a, b in pary]; sd = st.pstdev(d) or 1e-9; tt = st.fmean(d) / (sd / math.sqrt(len(d)))
        r[v] = {"n": len(pary), "srednio_proc": round(100 * st.fmean(a for a, _ in pary), 1), "t": round(tt, 2), "lepszy": bool(tt > 2.9)}
    W[g] = r; print(g, json.dumps(r))
W["zaliczone"] = [v for v in ("stop15", "stop25", "odbicie10") if sum(W[g][v]["lepszy"] for g in t.GRUPY) >= 2]
print("zaliczone:", W["zaliczone"]); json.dump(W, open(os.path.join(HERE, "wynik11.json"), "w"), indent=1)
