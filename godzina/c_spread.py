"""C: spread estimated from daily highs and lows (Corwin-Schultz 2012) vs the costs assumed in lab.py. Description only."""
import importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("lab", os.path.join(ROOT, "lab.py")); lab = importlib.util.module_from_spec(s); s.loader.exec_module(lab)
K = 3 - 2 * math.sqrt(2)


def cs(b):
    out = []
    for x, y in zip(b, b[1:]):
        if min(x[3], y[3]) <= 0:
            continue
        beta = math.log(x[2] / x[3]) ** 2 + math.log(y[2] / y[3]) ** 2
        gamma = math.log(max(x[2], y[2]) / min(x[3], y[3])) ** 2
        a = (math.sqrt(2 * beta) - math.sqrt(beta)) / K - math.sqrt(gamma / K)
        out.append(max(0.0, 2 * (math.exp(a) - 1) / (1 + math.exp(a))))
    return st.fmean(out) if out else None


def main():
    wyn = {}
    for rynek, (_, syms) in lab.RYNKI.items():
        sp = []
        for sym in syms.split():
            try:
                v = cs(lab.pobierz(sym, "1y", "1d"))
                if v is not None:
                    sp.append(v); wyn[sym] = round(100 * v, 3)
            except Exception as e:
                print("brak", sym, type(e).__name__)
        kup = lab.KOSZTY[rynek][0]
        wyn["_" + rynek] = {"spread_szacowany_proc": round(100 * st.median(sp), 3), "polowa_spreadu_na_strone_proc": round(50 * st.median(sp), 3),
                            "koszt_w_lab_na_strone_proc": round(100 * kup, 3)}
        print(rynek, wyn["_" + rynek])
    json.dump(wyn, open(os.path.join(HERE, "c_wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
