"""Short-term shorting of SPY (rule: krotka/REGULA.md). python3 krotka/test.py"""
import importlib.util, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
SPREAD, FIN = 0.0005, 0.03 / 252


def main():
    c = M.get("SPY", 915148800); d = sorted(k for k in c if k < "2026-01-01"); p = [c[k] for k in d]
    r = [0.0] + [p[i] / p[i - 1] - 1 for i in range(1, len(p))]
    sma = [None] * len(p)
    for i in range(199, len(p)):
        sma[i] = sum(p[i - 199:i + 1]) / 200
    def sygnal(w):
        pos = [0] * len(p); left = 0
        for i in range(200, len(p) - 1):
            below = p[i] < sma[i]
            if w == 1:
                pos[i + 1] = 1 if below else 0
            else:
                trig = below and (r[i] <= -0.02 if w == 2 else all(r[i - j] > 0 for j in range(3)))
                if trig:
                    left = 5
                if left > 0:
                    pos[i + 1] = 1; left -= 1
        return pos
    wyn = {}
    for w, nm in ((1, "trend (pod średnią 200)"), (2, "po spadku ≤ −2% w bessie"), (3, "po 3 wzrostach w bessie")):
        pos = sygnal(w); lata = {}; dni = 0; transakcji = 0
        for i in range(1, len(p)):
            x = 0.0
            if pos[i]:
                x = -r[i] - FIN; dni += 1
            if pos[i] != pos[i - 1]:
                x -= SPREAD; transakcji += pos[i]
            lata.setdefault(d[i][:4], []).append(x)
        roczne = {y: 1.0 for y in lata}
        for y, xs in lata.items():
            for x in xs:
                roczne[y] *= 1 + x
        roczne = {y: v - 1 for y, v in roczne.items() if y >= "2000"}
        v = list(roczne.values()); rnd = random.Random(5)
        bs = sorted(st.fmean(rnd.choice(v) for _ in v) for _ in range(6000)); lo = bs[int(0.05 / 3 * len(bs))]
        a = [x for y, x in roczne.items() if y <= "2012"]; b = [x for y, x in roczne.items() if y >= "2013"]
        pr = lambda xs: 1.0 if not xs else (lambda t: t)(eval("*".join("(1+%r)" % x for x in xs)))
        ok = pr(a) > 1 and pr(b) > 1 and lo > 0
        wyn[nm] = {"2000_2012_lacznie": round(100 * (pr(a) - 1)), "2013_2025_lacznie": round(100 * (pr(b) - 1)), "sredni_rok": round(100 * st.fmean(v), 1),
                   "dolna": round(100 * lo, 1), "lata_na_plus": "%d z %d" % (sum(x > 0 for x in v), len(v)), "dni_w_pozycji": dni, "wejsc": transakcji,
                   "najlepsze": {y: round(100 * x) for y, x in sorted(roczne.items(), key=lambda kv: -kv[1])[:3]}, "zaliczony": ok}
        print(nm, wyn[nm])
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
