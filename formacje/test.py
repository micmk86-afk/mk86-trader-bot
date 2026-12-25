"""Eight cheat-sheet patterns (rule: formacje/REGULA.md). Needs wykresy_yt/ohlcv.json.gz (made by wykresy_yt/test.py)."""
import gzip, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
COST = 0.002
NAZWY = {1: ("podwójne dno", 1, 20), 2: ("podwójny szczyt", -1, 20), 3: ("głowa z ramionami", -1, 20),
         4: ("odwrócona głowa z ramionami", 1, 20), 5: ("gwiazda poranna", 1, 5), 6: ("spadająca gwiazda", -1, 5),
         7: ("trzech białych żołnierzy", 1, 5), 8: ("flaga byka", 1, 10)}


def piv(x, hi, k=5):
    f = max if hi else min
    return [i for i in range(k, len(x) - k) if x[i] == f(x[i - k:i + k + 1])]


def sygnaly(rows):
    o, h, l, c = ([r[i] for r in rows] for i in range(1, 5)); n = len(rows)
    out = {k: set() for k in NAZWY}
    PH, PL = piv(h, True), piv(l, False)
    def dwa(P, x, hi, k):
        for a, b in zip(P, P[1:]):
            if not 10 <= b - a <= 60 or abs(x[b] / x[a] - 1) > 0.03:
                continue
            seg = (l if hi else h)[a:b + 1]; neck = min(seg) if hi else max(seg)
            if (neck > min(x[a], x[b]) * 0.95) if hi else (neck < max(x[a], x[b]) * 1.05):
                continue
            for i in range(b + 5 + 1, min(n, b + 31)):   # pivot b only known 5 sessions later
                if (c[i] < neck) if hi else (c[i] > neck):
                    out[k].add(i); break
    dwa(PL, l, False, 1); dwa(PH, h, True, 2)
    def hs(P, x, hi, k):
        for a, b, d in zip(P, P[1:], P[2:]):
            if hi and not (h[b] >= 1.03 * max(h[a], h[d]) and abs(h[a] / h[d] - 1) <= 0.05):
                continue
            if not hi and not (l[b] <= 0.97 * min(l[a], l[d]) and abs(l[a] / l[d] - 1) <= 0.05):
                continue
            neck = min(min(l[a:b + 1]), min(l[b:d + 1])) if hi else max(max(h[a:b + 1]), max(h[b:d + 1]))
            for i in range(d + 6, min(n, d + 31)):
                if (c[i] < neck) if hi else (c[i] > neck):
                    out[k].add(i); break
    hs(PH, h, True, 3); hs(PL, l, False, 4)
    for i in range(20, n):
        b0 = abs(c[i] - o[i]); r0 = h[i] - l[i]
        if c[i - 3] and c[i - 3] / c[i - 8] - 1 <= -0.03:
            b2 = abs(c[i - 2] - o[i - 2])
            if c[i - 2] < o[i - 2] and h[i - 2] > l[i - 2] and b2 >= 0.6 * (h[i - 2] - l[i - 2]) and abs(c[i - 1] - o[i - 1]) <= 0.3 * b2 \
                    and c[i] > o[i] and c[i] > (o[i - 2] + c[i - 2]) / 2:
                out[5].add(i)
        if c[i] / c[i - 5] - 1 >= 0.03 and r0 > 0 and h[i] - max(o[i], c[i]) >= 2 * max(b0, 1e-9) and min(o[i], c[i]) - l[i] <= b0:
            out[6].add(i)
        if all(c[i - j] > o[i - j] and h[i - j] > l[i - j] and (c[i - j] - l[i - j]) >= 0.75 * (h[i - j] - l[i - j]) for j in range(3)) \
                and c[i] > c[i - 1] > c[i - 2] and o[i - 2] <= o[i - 1] <= c[i - 2] and o[i - 1] <= o[i] <= c[i - 1]:
            out[7].add(i)
    for i in range(30, n):
        for m in range(5, 16):
            s = i - m          # consolidation = s .. i-1, pole ends at s-1
            if s - 11 < 0:
                break
            top, bot = max(h[s:i]), min(l[s:i])
            pole_lo = min(l[s - 11:s]); pole = c[s - 1] - pole_lo
            if pole_lo > 0 and pole / pole_lo >= 0.10 and top - bot <= 0.5 * pole and c[i] > top and c[i - 1] <= top:
                out[8].add(i); break
    return out


def main():
    D = json.load(gzip.open(os.path.join(ROOT, "wykresy_yt", "ohlcv.json.gz"), "rt"))
    ev = {k: [] for k in NAZWY}
    for t, rows in D.items():
        if len(rows) < 500:
            continue
        c = [r[4] for r in rows]
        base = {n: st.fmean(c[i + n] / c[i] - 1 for i in range(len(c) - n)) for n in (5, 10, 20)}
        last = {k: -99 for k in NAZWY}
        for k, idx in sygnaly(rows).items():
            _, kier, n = NAZWY[k]
            for i in sorted(idx):
                if i + n < len(c) and i - last[k] >= n:
                    ev[k].append((rows[i][0], kier * (c[i + n] / c[i] - 1 - base[n]) - COST)); last[k] = i
    wyn = {}
    for k, e in ev.items():
        nm = NAZWY[k][0]
        if len(e) < 30:
            wyn[nm] = {"sygnalow": len(e), "zaliczona": False, "uwaga": "za mało sygnałów"}; print(nm, wyn[nm]); continue
        mies = {}
        for d, x in e:
            mies.setdefault(d[:7], []).append(x)
        ks = list(mies); rnd = random.Random(k); bs = []
        for _ in range(4000):
            bs.append(st.fmean([x for m in (rnd.choice(ks) for _ in ks) for x in mies[m]]))
        bs.sort(); lo = bs[int(0.05 / 8 * len(bs))]
        a = [x for d, x in e if d < "2015"]; b = [x for d, x in e if d >= "2015"]; sr = st.fmean(x for _, x in e)
        wyn[nm] = {"kierunek": "Buy" if NAZWY[k][1] > 0 else "Sell", "sygnalow": len(e), "srednio_pkt": round(100 * sr, 2), "dolna": round(100 * lo, 2),
                   "trafien_proc": round(100 * sum(x > 0 for _, x in e) / len(e)), "2005_2014": round(100 * st.fmean(a), 2) if a else None,
                   "2015_2025": round(100 * st.fmean(b), 2) if b else None, "zaliczona": sr > 0 and lo > 0 and bool(a and b) and st.fmean(a) > 0 and st.fmean(b) > 0}
        print(nm, wyn[nm])
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
