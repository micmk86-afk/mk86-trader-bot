"""Test z REGULA.md: ORB na spółkach w grze. Użycie: python3 ulepszenie_orb/test.py"""
import os, random, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import backtest as bt, statystyki_spolek as ss, paper

NOT_STOCKS = set(paper.RISK_ETFS) | {"IEF", "TLT", "ARKK", "SOXL", "TQQQ", "SQQQ", "SPXL", "UVXY", "VXX", "SMH", "XBI", "KRE", "XOP"}


def atr_rvol(sess):
    """{data: (ATR14, RVOL, cena otwarcia)} z 14 poprzednich sesji."""
    ds = sorted(sess); out = {}
    for k in range(14, len(ds)):
        prev = [sess[d] for d in ds[k - 14:k]]
        trs = []
        for j, bs in enumerate(prev):
            hi = max(b[2] for b in bs); lo = min(b[3] for b in bs)
            pc = (sess[ds[k - 15 + j]][-1][4]) if k - 15 + j >= 0 else bs[0][1]
            trs.append(max(hi - lo, abs(hi - pc), abs(lo - pc)))
        v0 = sum(bs[0][5] for bs in prev) / 14
        bs = sess[ds[k]]
        out[ds[k]] = (sum(trs) / 14, bs[0][5] / v0 if v0 > 0 else 0, bs[0][1])
    return out


def trade_p(bs, atr, cost):
    o0, c0 = bs[0][1], bs[0][4]
    if c0 == o0: return None
    side = 1 if c0 > o0 else -1
    entry = bs[1][1]; risk = 0.1 * atr; stop = entry - side * risk
    ex = None
    for j, (t, o, h, l, c, v) in enumerate(bs[1:], 1):
        if t.time() >= dt.time(15, 55): ex = o; break
        if j > 1 and (o <= stop if side > 0 else o >= stop): ex = o; break
        if (l <= stop) if side > 0 else (h >= stop): ex = stop; break
    if ex is None: ex = bs[-1][4]
    return side * (ex - entry) / risk - cost * (entry + ex) / risk


def ci(tr, n=3000):
    by = {}
    for d, r in tr: by.setdefault(d, []).append(r)
    days = list(by.values()); random.seed(7); ms = []
    for _ in range(n):
        s = [x for _ in days for x in random.choice(days)]; ms.append(sum(s) / len(s))
    ms.sort(); return ms[int(.025 * n)], ms[int(.975 * n)]


def show(name, tr, split, verdict=False):
    if not tr: print(name, "brak"); return
    rs = [r for _, r in tr]; m = sum(rs) / len(rs); lo, hi = ci(tr)
    h1 = [r for d, r in tr if d < split]; h2 = [r for d, r in tr if d >= split]
    m1, m2 = sum(h1) / max(1, len(h1)), sum(h2) / max(1, len(h2))
    win = sum(r > 0 for r in rs) / len(rs)
    ok = m > 0 and lo > 0 and m1 > 0 and m2 > 0
    print("%-46s n=%5d dni=%3d traf.=%3.0f%% śr.=%+.3fR [%+.3f; %+.3f]  połowy %+.3f / %+.3f%s" % (
        name, len(rs), len({d for d, _ in tr}), 100 * win, m, lo, hi, m1, m2,
        ("  => " + ("PRZECHODZI" if ok else "nie przechodzi")) if verdict else ""))


def main():
    sess = {s: v for s, v in ss.all_sessions().items() if s not in NOT_STOCKS}
    feats = {s: atr_rvol(v) for s, v in sess.items()}
    days = sorted({d for f in feats.values() for d in f})
    split = days[len(days) // 2]
    print("sesje z pomiarami: %d (%s – %s), spółek: %d, podział połów: %s" % (len(days), days[0], days[-1], len(sess), split))
    inplay = {}
    for d in days:
        c = [(f[d][1], s) for s, f in feats.items() if d in f and f[d][2] > 5 and f[d][0] > 0.5 and f[d][1] >= 1.0]
        inplay[d] = [s for _, s in sorted(c, reverse=True)[:20]]
    for cost in (0.0002, 0.002):
        print("\n=== koszt %.2f%% na stronę ===" % (100 * cost))
        P = [(d, r) for d in days for s in inplay[d] for r in [trade_p(sess[s][d], feats[s][d][0], cost)] if r is not None]
        cfg = {"or_min": 15, "stop": "mid", "r": 2.0, "cost": cost}
        A = [(d, t["R"]) for d in days for s in paper.WATCHLIST if d in sess.get(s, {}) for t in [bt.orb_day(sess[s][d], cfg)] if t]
        B = [(d, t["R"]) for d in days for s in inplay[d] for t in [bt.orb_day(sess[s][d], cfg)] if t]
        C = [(d, t["R"]) for d in days for s in paper.WATCHLIST if d in sess.get(s, {}) for t in [bt.orb_day(sess[s][d], dict(cfg, r=1000))] if t]
        show("P spółki w grze, kierunek 1. świecy, do 15:55", P, split, True)
        show("A obecna reguła bota, lista 20 spółek", A, split)
        show("B obecna reguła na spółkach w grze", B, split, True)
        show("C obecna reguła, lista, bez celu (do 15:55)", C, split)
        if cost == 0.0002:
            longs = [(d, r) for d in days for s in inplay[d] for r in [trade_p(sess[s][d], feats[s][d][0], cost)]
                     if r is not None and sess[s][d][0][4] > sess[s][d][0][1]]
            show("   P tylko kupno (informacyjnie)", longs, split)


if __name__ == "__main__":
    main()
