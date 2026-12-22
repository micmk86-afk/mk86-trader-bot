"""Test strategii Data Trader (zob. REGULA.md). Użycie: python3 test.py KATALOG_Z_DANYMI"""
import json, os, sys, random, datetime as dt
D = sys.argv[1]
FX = ["EURUSD=X", "GBPUSD=X", "USDJPY=X", "AUDUSD=X", "USDCAD=X", "USDCHF=X"]

def load(p):
    r = json.load(open(p))["chart"]["result"][0]; q = r["indicators"]["quote"][0]
    rows = [(t, o, h, l, c) for t, o, h, l, c in zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"]) if None not in (o, h, l, c)]
    return rows

def ema(xs, n):
    k = 2 / (n + 1); out = []; e = xs[0]
    for x in xs: e = x * k + e * (1 - k); out.append(e)
    return out

def macd(c):
    m = [a - b for a, b in zip(ema(c, 12), ema(c, 26))]; s = ema(m, 9); return m, s

def psar(h, l, af0=0.02, mx=0.2):
    n = len(h); sar = [0.0] * n; up = [True] * n
    bull = True; af = af0; ep = h[0]; sar[0] = l[0]
    for i in range(1, n):
        s = sar[i - 1] + af * (ep - sar[i - 1])
        if bull:
            s = min(s, l[i - 1], l[i - 2] if i > 1 else l[i - 1])
            if l[i] < s: bull = False; s = ep; ep = l[i]; af = af0
            elif h[i] > ep: ep = h[i]; af = min(af + af0, mx)
        else:
            s = max(s, h[i - 1], h[i - 2] if i > 1 else h[i - 1])
            if h[i] > s: bull = True; s = ep; ep = h[i]; af = af0
            elif l[i] < ep: ep = l[i]; af = min(af + af0, mx)
        sar[i] = s; up[i] = bull
    return sar, up

def run(rows, i0, side, entry, stop, target, cost):
    """Od świecy i0 (włącznie). side +1/-1. Zwraca (R, indeks wyjścia)."""
    risk = abs(entry - stop)
    if risk <= 0: return None
    for j in range(i0, len(rows)):
        _, o, h, l, c = rows[j]
        if side > 0:
            if l <= stop: ex = min(o, stop) if j > i0 else stop; break
            if h >= target: ex = max(o, target) if j > i0 else target; break
        else:
            if h >= stop: ex = max(o, stop) if j > i0 else stop; break
            if l <= target: ex = min(o, target) if j > i0 else target; break
    else:
        return None
    return side * (ex - entry) / risk - 2 * cost * entry / risk, j

def d1(rows, cost, cap=None):
    t = [r[0] for r in rows]; o = [r[1] for r in rows]; h = [r[2] for r in rows]; l = [r[3] for r in rows]; c = [r[4] for r in rows]
    e200 = ema(c, 200); m, s = macd(c); sar, up = psar(h, l)
    out = []; i = 201; lastx = 0
    while i < len(rows) - 1:
        if i <= lastx: i += 1; continue
        for side in (1, -1):
            trend = c[i] > e200[i] if side > 0 else c[i] < e200[i]
            mon = m[i] > s[i] if side > 0 else m[i] < s[i]
            sarok = up[i] if side > 0 else not up[i]
            cross_now = mon and ((m[i - 1] <= s[i - 1]) if side > 0 else (m[i - 1] >= s[i - 1]))
            flip_now = sarok and (up[i - 1] != up[i])
            recent = any(((m[k] > s[k] and m[k - 1] <= s[k - 1]) if side > 0 else (m[k] < s[k] and m[k - 1] >= s[k - 1])) for k in range(i - 5, i + 1))
            if trend and mon and sarok and (cross_now or (flip_now and recent)):
                entry = o[i + 1]; stop = sar[i]
                if (stop >= entry) if side > 0 else (stop <= entry): continue
                if cap: stop = max(stop, entry * (1 - cap)) if side > 0 else min(stop, entry * (1 + cap))
                target = entry + side * abs(entry - stop)
                r = run(rows, i + 1, side, entry, stop, target, cost)
                if r: out.append((t[i + 1], r[0])); lastx = r[1]
                break
        i += 1
    return out

def pivots(h, l):
    ph, pl = [], []
    for i in range(2, len(h) - 2):
        if h[i] == max(h[i - 2:i + 3]): ph.append(i)
        if l[i] == min(l[i - 2:i + 3]): pl.append(i)
    return ph, pl

def d3(rows, cost):
    t = [r[0] for r in rows]; o = [r[1] for r in rows]; h = [r[2] for r in rows]; l = [r[3] for r in rows]; c = [r[4] for r in rows]
    m, s = macd(c); ph, pl = pivots(h, l)
    out = []; used = set(); lastx = 0
    for side in (1, -1):
        piv = ph if side > 0 else pl
        ext = h if side > 0 else l; opp = l if side > 0 else h
        better = (lambda a, b: a > b) if side > 0 else (lambda a, b: a < b)
        for t0 in range(60, len(rows) - 5):
            conf = [p for p in piv if p + 2 <= t0]
            if len(conf) < 2: continue
            a, b = conf[-2], conf[-1]
            if (side, b) in used: continue
            falling = ext[a] > ext[b] if side > 0 else ext[a] < ext[b]
            brk = c[t0] > ext[b] if side > 0 else c[t0] < ext[b]
            mok = m[t0] > s[t0] if side > 0 else m[t0] < s[t0]
            if not (falling and brk and mok): continue
            used.add((side, b))
            base = min(l[b:t0 + 1]) if side > 0 else max(h[b:t0 + 1])
            # szczyt fali: pierwszy szczyt potwierdzony po wybiciu, czekamy najwyżej 30 świec
            wave = next((p for p in piv if p >= t0 and p + 2 <= t0 + 30), None)
            if wave is None: continue
            cb = wave + 2
            if cb >= len(rows) - 1: continue
            if any(not better(opp[k], base) and opp[k] != base for k in range(t0, cb + 1)): continue
            hi = ext[wave]; rng = abs(hi - base)
            entry = hi - side * 0.618 * rng; stop = hi - side * 0.786 * rng
            if (c[cb] <= stop) if side > 0 else (c[cb] >= stop): continue
            for j in range(cb + 1, min(cb + 31, len(rows))):
                if j <= lastx and side > 0: pass
                if better(ext[j], hi): break
                touched = l[j] <= entry if side > 0 else h[j] >= entry
                if touched:
                    fill = min(o[j], entry) if side > 0 else max(o[j], entry)
                    if (fill <= stop) if side > 0 else (fill >= stop): break
                    r = run(rows, j, side, fill, stop, hi, cost)
                    if r: out.append((t[j], r[0]))
                    break
    return out

def ci(trades, n=3000):
    by = {}
    for ts, r in trades: by.setdefault(dt.datetime.utcfromtimestamp(ts).date(), []).append(r)
    days = list(by.values()); random.seed(1); ms = []
    for _ in range(n):
        smp = [x for _ in days for x in random.choice(days)]; ms.append(sum(smp) / len(smp))
    ms.sort(); return ms[int(.025 * n)], ms[int(.975 * n)]

def summary(name, trades, split):
    if not trades: return f"{name}: brak transakcji", False
    rs = [r for _, r in trades]; mean = sum(rs) / len(rs); lo, hi = ci(trades)
    h1 = [r for ts, r in trades if ts < split]; h2 = [r for ts, r in trades if ts >= split]
    m1 = sum(h1) / len(h1) if h1 else 0; m2 = sum(h2) / len(h2) if h2 else 0
    win = sum(r > 0 for r in rs) / len(rs)
    return (f"{name}: n={len(rs)}, trafienia {win:.0%}, średnio {mean:+.3f}R [{lo:+.3f}, {hi:+.3f}], "
            f"połowy {m1:+.3f}R / {m2:+.3f}R"), (mean > 0 and lo > 0 and m1 > 0 and m2 > 0)

if __name__ == "__main__":
    res = {k: {"fx": [], "st": []} for k in ("D1", "D1cap", "D3")}; allts = []
    for f in sorted(os.listdir(D)):
        if not f.endswith("_1h.json"): continue
        sym = f[:-8]; rows = load(os.path.join(D, f))
        if len(rows) < 500: continue
        g = "fx" if sym in FX else "st"; cost = 0.0001 if g == "fx" else 0.0005
        allts += [rows[0][0], rows[-1][0]]
        res["D1"][g] += d1(rows, cost); res["D1cap"][g] += d1(rows, cost, cap=0.007); res["D3"][g] += d3(rows, cost)
    split = (min(allts) + max(allts)) / 2
    print("podział połów:", dt.datetime.utcfromtimestamp(split).date())
    for k in res:
        allt = res[k]["fx"] + res[k]["st"]
        line, ok = summary(k + " razem", allt, split); print(line)
        oks = [ok]
        for g in ("fx", "st"):
            l2, o2 = summary(f"   {k} {'waluty' if g == 'fx' else 'akcje'}", res[k][g], split); print(l2)
            rs = [r for _, r in res[k][g]]; oks.append(bool(rs) and sum(rs) / len(rs) > 0)
        print(f"   => {k}: {'PRZECHODZI' if all(oks) else 'nie przechodzi'}")
    p = os.path.join(D, "EURUSD=X_30m.json")
    if os.path.exists(p):
        print(summary("D1 EURUSD 30 min (warunki z filmu, 60 dni)", d1(load(p), 0.0001), 0)[0])
