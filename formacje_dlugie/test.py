"""Cheat-sheet patterns on weekly and monthly bars (rule: formacje_dlugie/REGULA.md)."""
import datetime as dt, gzip, importlib.util, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("f", os.path.join(ROOT, "formacje", "test.py")); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)
COST = 0.002


def agreguj(rows, klucz):
    out, cur = [], None
    for d, o, h, l, c, v in rows:
        k = klucz(d)
        if cur and cur[0] == k:
            cur[1][2] = max(cur[1][2], h); cur[1][3] = min(cur[1][3], l); cur[1][4] = c; cur[1][5] += v; cur[1][0] = d
        else:
            if cur:
                out.append(cur[1])
            cur = (k, [d, o, h, l, c, v])
    if cur:
        out.append(cur[1])
    return out


def main():
    D = json.load(gzip.open(os.path.join(ROOT, "wykresy_yt", "ohlcv.json.gz"), "rt"))
    ramy = {"tydzień": (lambda d: dt.date.fromisoformat(d).isocalendar()[:2], 4, 8), "miesiąc": (lambda d: d[:7], 3, 6)}
    wyn = {}
    for rama, (kl, n_sw, n_fw) in ramy.items():
        ev = {k: [] for k in F.NAZWY}
        for t, rows in D.items():
            bars = agreguj(rows, kl)
            if len(bars) < 60:
                continue
            c = [b[4] for b in bars]
            for k, idx in F.sygnaly(bars).items():
                kier = F.NAZWY[k][1]; n = n_sw if k in (5, 6, 7) else n_fw
                base = st.fmean(c[i + n] / c[i] - 1 for i in range(len(c) - n))
                last = -99
                for i in sorted(idx):
                    if i + n < len(c) and i - last >= n:
                        ev[k].append((bars[i][0], kier * (c[i + n] / c[i] - 1 - base) - COST)); last = i
        for k, e in ev.items():
            nm = "%s, %s" % (F.NAZWY[k][0], rama)
            if len(e) < 30:
                wyn[nm] = {"sygnalow": len(e), "zaliczona": False, "uwaga": "za mało sygnałów"}; print(nm, wyn[nm]); continue
            mies = {}
            for d, x in e:
                mies.setdefault(d[:7], []).append(x)
            ks = list(mies); rnd = random.Random(k); bs = sorted(st.fmean([x for m in (rnd.choice(ks) for _ in ks) for x in mies[m]]) for _ in range(4000))
            lo = bs[int(0.05 / 16 * len(bs))]
            a = [x for d, x in e if d < "2015"]; b = [x for d, x in e if d >= "2015"]; sr = st.fmean(x for _, x in e)
            wyn[nm] = {"sygnalow": len(e), "srednio_pkt": round(100 * sr, 2), "dolna": round(100 * lo, 2), "trafien_proc": round(100 * sum(x > 0 for _, x in e) / len(e)),
                       "2005_2014": round(100 * st.fmean(a), 2) if a else None, "2015_2025": round(100 * st.fmean(b), 2) if b else None,
                       "zaliczona": sr > 0 and lo > 0 and bool(a and b) and st.fmean(a) > 0 and st.fmean(b) > 0}
            print(nm, wyn[nm])
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
