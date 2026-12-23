"""Sprawdzenie reguły S3 (RSI < 30): poprawka na 5 prób w USA i niezależny test na spółkach z GPW."""
import datetime as dt, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "raporty"))
import importlib.util
spec = importlib.util.spec_from_file_location("sk", os.path.join(HERE, "test.py")); sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
spec = importlib.util.spec_from_file_location("rap", os.path.join(ROOT, "raporty", "test.py")); rap = importlib.util.module_from_spec(spec); spec.loader.exec_module(rap)


def boot(rows, alpha, n=6000, seed=7):
    by = {}
    for ym, x in rows:
        by.setdefault(ym, []).append(x)
    ks = list(by); rnd = random.Random(seed); ms = []
    for _ in range(n):
        pick = [by[rnd.choice(ks)] for _ in ks]
        ms.append(sum(map(sum, pick)) / sum(map(len, pick)))
    ms.sort()
    return ms[int(alpha / 2 * n)], ms[int((1 - alpha / 2) * n) - 1]


def usa():
    spy = {r[0]: r for r in sk.dane("SPY")}; out = []
    for s in sk.LISTA_BOTA + sk.SP500:
        rows = sk.dane(s)
        if len(rows) < 600:
            continue
        for i in sk.sygnaly(rows)["S3"]:
            e, x = rows[i + 1], rows[i + 20]
            if rows[i][0] >= "2021" and e[0] in spy and x[0] in spy:
                out.append((rows[i][0][:7], (x[2] / e[1] - 1) - (spy[x[0]][2] / spy[e[0]][1] - 1) - sk.KOSZT))
    return out


def gpw():
    px = {s: rap.dzienne(s) for s in rap.SPOLKI}
    px = {s: p for s, p in px.items() if len(p) >= 500}
    days = sorted({d for p in px.values() for d in p})
    rets = {s: {} for s in px}
    for s, p in px.items():
        ds = sorted(p)
        for a, b in zip(ds, ds[1:]):
            rets[s][b] = p[b] / p[a] - 1
    mean = {d: st.fmean(x) for d in days if len(x := [r[d] for r in rets.values() if d in r and abs(r[d]) < .6]) >= 5}
    out = []
    for s, p in px.items():
        ds = [d for d in sorted(p) if d in mean]
        c = [p[d] for d in ds]
        R = sk.rsi(c); last = -99
        for i in range(253, len(ds) - 21):
            if R[i] is not None and R[i] < 30 and i - last >= 10:
                last = i
                if ds[i] < "2016":
                    continue
                rynek = 1.0
                for d2 in ds[i + 2:i + 21]:
                    rynek *= 1 + mean[d2]
                out.append((ds[i][:7], c[i + 20] / c[i + 1] - 1 - (rynek - 1) - 0.004))
    return out


if __name__ == "__main__":
    u = usa(); lo, hi = boot(u, 0.01)
    g = gpw(); lo2, hi2 = boot(g, 0.05)
    t = ["## Sprawdzenie S3 (RSI < 30)", "",
         "1. USA od 2021, przedział 99%% (poprawka na 5 prób): średnio %s, [%s; %s] → **%s**" % (
             sk.pct(st.fmean(x for _, x in u)), sk.pct(lo), sk.pct(hi), "przeszło" if lo > 0 else "nie przeszło"),
         "2. GPW od 2016 (31 spółek, ponad średnią spółek, koszt 0,4%%, kupno na zamknięciu dnia po sygnale): "
         "%d sygnałów, średnio %s, przedział 95%% [%s; %s] → **%s**" % (
             len(g), sk.pct(st.fmean(x for _, x in g)), sk.pct(lo2), sk.pct(hi2), "przeszło" if lo2 > 0 else "nie przeszło"), ""]
    open(os.path.join(HERE, "WYNIKI.md"), "a").write("\n".join(t) + "\n")
    print("\n".join(t))
