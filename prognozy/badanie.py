"""Walk-forward study (rule: prognozy/REGULA.md)."""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import model as M
CACHE = "/tmp/prognozy_cache"


def badaj(sym, h, vix):
    ser = M.pobierz(sym, CACHE)
    d, X, c, _ = M.cechy(ser, vix if sym in M.USA else None)
    n = len(d) - h
    y = (c[h:h + n] > c[:n]).astype(int); X = X[:n]; d = d[:n]
    lata = sorted({x.year for x in d}); start = lata[0] + 5
    pred, bazy, real, idx = [], [], [], []
    for Y in range(start, lata[-1] + 1):
        tr = [i for i in range(n) if d[i].year < Y and i + h < n and d[i + h].year < Y]
        te = [i for i in range(n) if d[i].year == Y]
        if len(tr) < 500 or not te:
            continue
        m = M.model().fit(X[tr], y[tr])
        p = m.predict_proba(X[te])[:, 1]
        pred += list(p); bazy += [y[tr].mean()] * len(te); real += list(y[te]); idx += te
    p, b, r = np.array(pred), np.array(bazy), np.array(real)
    traf = ((p > 0.5) == r).mean(); zawsze = r.mean()
    # z for accuracy difference vs always-up on non-overlapping sample (every h-th)
    sel = np.arange(0, len(r), h)
    diff = ((p[sel] > 0.5) == r[sel]).astype(float) - r[sel]
    z = diff.mean() / (diff.std() / math.sqrt(len(sel))) if diff.std() > 0 else 0.0
    half = len(sel) // 2
    znaki = [diff[:half].mean(), diff[half:].mean()]
    brier_m, brier_b = ((p - r) ** 2).mean(), ((b - r) ** 2).mean()
    # strategy: hold h days when p > 0.55 (non-overlapping steps)
    koszt = 0.002 if "-USD" in sym else 0.001
    eq_s, eq_h = 1.0, 1.0
    for j in sel:
        i = idx[j]
        if i + h >= len(c):
            break
        ret = c[i + h] / c[i] - 1
        eq_h *= 1 + ret
        if p[j] > 0.55:
            eq_s *= (1 + ret) * (1 - 2 * koszt)
    lat = len(sel) * h / (365 if "-USD" in sym else 252)
    w = {"od": int(d[idx[0]].year), "prognoz": len(r), "trafnosc": round(100 * float(traf), 1), "zawsze_w_gore": round(100 * float(zawsze), 1),
         "z": round(float(z), 2), "polowy_przewaga_pkt": [round(100 * float(x), 1) for x in znaki], "brier_model": round(float(brier_m), 4), "brier_baza": round(float(brier_b), 4),
         "strategia_rocznie": round(100 * (eq_s ** (1 / lat) - 1), 2), "trzymanie_rocznie": round(100 * (eq_h ** (1 / lat) - 1), 2)}
    w["zaliczony"] = bool(z > 3.1 and all(x > 0 for x in znaki) and brier_m < brier_b)
    return w


def main():
    vix = M.pobierz("^VIX", CACHE)
    W = {}
    for sym in M.RYNKI:
        for h in M.HORYZONTY:
            try:
                W["%s|%d" % (sym, h)] = badaj(sym, h, vix)
            except Exception as e:
                W["%s|%d" % (sym, h)] = {"blad": "%s %s" % (type(e).__name__, e)}
            print(sym, h, json.dumps(W["%s|%d" % (sym, h)]), flush=True)
    W["zaliczonych"] = sum(1 for v in W.values() if isinstance(v, dict) and v.get("zaliczony"))
    json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), indent=1)
    print("zaliczonych:", W["zaliczonych"])


if __name__ == "__main__":
    main()
