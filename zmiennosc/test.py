"""Volatility-managed equity share in the IKE plan (rule: zmiennosc/REGULA.md). python3 zmiennosc/test.py"""
import importlib.util, math, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("ih", os.path.join(ROOT, "ike_historia", "test.py"))
ih = importlib.util.module_from_spec(spec); spec.loader.exec_module(ih)
KOSZT = 0.006


def nogi():
    acwi, xeon, tbsp, ief = ih.hist("ACWI"), ih.hist("XEON.DE"), ih.hist("ETFBTBSP.WA"), ih.hist("IEF")
    usd, eur = ih.hist("PLN=X"), ih.hist("EURPLN=X")
    start = max(min(acwi), min(xeon), min(usd), min(eur))
    days = sorted(d for d in set(acwi) | set(xeon) | set(eur) if d >= start and d.weekday() < 5)
    A, X, T, U, R, I = (ih.ffill(s, days) for s in (acwi, xeon, tbsp, usd, eur, ief))
    t0 = min(tbsp)
    eq = {d: A[d] * U[d] for d in days}; cash = {d: X[d] * R[d] for d in days}
    b, v, prev = {}, 1.0, None
    for d in days:
        if prev is not None:
            v *= T[d] / T[prev] if (d > t0 and T.get(prev)) else (I[d] * U[d]) / (I[prev] * U[prev])
        b[d] = v; prev = d
    return days, eq, b, cash


def symuluj(days, eq, b, cash, udzial):
    """udzial(i) -> equity share for the month starting at day i; rebalanced on the first day of each month."""
    nav, w, hist, prev, obrot = 1.0, None, [], None, 0.0
    for i, d in enumerate(days):
        if prev is not None:
            nav *= sum(w[k] * p[k][d] / p[k][prev] for k in w)
            w = {k: w[k] * p[k][d] / p[k][prev] for k in w}; s = sum(w.values()); w = {k: x / s for k, x in w.items()}
        if prev is None or d.month != prev.month:
            e = udzial(i)
            nowe = {"e": e, "b": (1 - e) * 35 / 75, "c": (1 - e) * 40 / 75}
            if w:
                zm = abs(nowe["e"] - w["e"]); nav *= 1 - KOSZT * zm; obrot += zm
            w = nowe
        hist.append((d, nav, w["e"])); prev = d
    return hist


p = {}


def staty(h, od=None, do=None):
    h = [x for x in h if (od is None or x[0] >= od) and (do is None or x[0] <= do)]
    lata = (h[-1][0] - h[0][0]).days / 365.25
    cagr = (h[-1][1] / h[0][1]) ** (1 / lata) - 1
    szczyt, mdd = 0, 0
    for _, v, _ in h:
        szczyt = max(szczyt, v); mdd = min(mdd, v / szczyt - 1)
    return cagr, mdd, st.fmean(x[2] for x in h)


def main():
    import datetime as dt
    days, eq, b, cash = nogi()
    p.update({"e": eq, "b": b, "c": cash})
    r = [math.log(eq[days[i]] / eq[days[i - 1]]) for i in range(1, len(days))]
    vol = [None] + [st.pstdev(r[max(0, i - 21):i]) * math.sqrt(252) if i >= 21 else None for i in range(1, len(days))]
    def vt(i):
        if vol[i] is None:
            return 0.25
        past = sorted(x for x in vol[:i] if x)
        cel = past[len(past) // 2] if len(past) > 60 else vol[i]
        return min(0.35, max(0.125, 0.25 * cel / vol[i]))
    H_vt = symuluj(days, eq, b, cash, vt)
    sr = st.fmean(x[2] for x in H_vt)
    H_25 = symuluj(days, eq, b, cash, lambda i: 0.25)
    H_sr = symuluj(days, eq, b, cash, lambda i: sr)
    L = ["Okres %s – %s" % (days[0], days[-1])]
    okresy = [("cały", None, None), ("2008–2016", None, dt.date(2016, 12, 31)), ("2017–2026", dt.date(2017, 1, 1), None)]
    ok = True
    for nm, od, do in okresy:
        a, s, v = staty(H_vt, od, do), staty(H_25, od, do), staty(H_sr, od, do)
        L.append("%s: sterowanie %+.2f%%/rok, spadek %.1f%%, śr. akcje %.0f%% | stałe 25%% %+.2f%%, %.1f%% | stałe %.0f%% %+.2f%%, %.1f%%" % (
            nm, 100 * a[0], 100 * a[1], 100 * a[2], 100 * s[0], 100 * s[1], 100 * sr, 100 * v[0], 100 * v[1]))
        if nm != "cały":
            ok = ok and a[1] > s[1] and a[1] > v[1] and a[0] >= v[0] - 0.002
    L.append("→ %s" % ("ZALICZONE" if ok else "NIEZALICZONE"))
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
