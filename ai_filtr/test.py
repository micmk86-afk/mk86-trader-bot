"""AI meta-labeling filter for ORB (rule: ai_filtr/REGULA.md). python3 ai_filtr/test.py → wynik.txt"""
import os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "ulepszenie_orb"))
import backtest as bt, statystyki_spolek as ss
from filtry import daily_close, prev, CFG


def dane():
    uni, vix, rows = ss.all_sessions(), daily_close("^VIX"), []
    for sym, sess in uni.items():
        days = sorted(sess)
        for i, d in enumerate(days):
            bs = sess[d]
            t = bt.orb_day(bs, CFG)
            if not t or i < 10:
                continue
            hist = sorted(sum(b[5] for b in sess[x][:3]) for x in days[i - 10:i])
            med = hist[len(hist) // 2]
            hi, lo = max(b[2] for b in bs[:3]), min(b[3] for b in bs[:3])
            h, m = map(int, t["time"].split(":"))
            v = prev(vix, d)
            rows.append({"d": d, "R": t["R"], "x": [
                (bs[0][1] / sess[days[i - 1]][-1][4] - 1) * 100, sum(b[5] for b in bs[:3]) / med if med else 0,
                (hi - lo) / bs[0][1] * 100, v if v is not None else 20.0, (h - 9) * 60 + m - 30, d.weekday(),
                (t["entry"] - t["stop"]) / t["entry"] * 100]})
    return rows


def ci(ts, boots=4000, seed=5):
    by = {}
    for d, r in ts:
        by.setdefault(d, []).append(r)
    dni = list(by); rnd = random.Random(seed); ms = []
    for _ in range(boots):
        pick = [by[rnd.choice(dni)] for _ in dni]
        ms.append(sum(map(sum, pick)) / sum(map(len, pick)))
    ms.sort()
    return ms[int(.025 * boots)], ms[int(.975 * boots) - 1]


def main():
    from sklearn.ensemble import HistGradientBoostingClassifier
    rows = dane()
    dni = sorted({r["d"] for r in rows})
    granica = dni[30]
    ucz = [r for r in rows if r["d"] < granica]; ocen = [r for r in rows if r["d"] >= granica]
    model = HistGradientBoostingClassifier(random_state=0).fit([r["x"] for r in ucz], [r["R"] > 0 for r in ucz])
    p_ucz = sorted(model.predict_proba([r["x"] for r in ucz])[:, 1])
    prog = p_ucz[int(0.7 * len(p_ucz))]
    p = model.predict_proba([r["x"] for r in ocen])[:, 1]
    wyb = [(r["d"], r["R"]) for r, q in zip(ocen, p) if q >= prog]
    wsz = st.fmean(r["R"] for r in ocen)
    m = st.fmean(x for _, x in wyb) if wyb else float("nan")
    lo, hi = ci(wyb) if len(wyb) > 30 else (float("nan"), float("nan"))
    rnd = random.Random(7); k = len(wyb)
    malpa = sorted(st.fmean(rnd.sample([r["R"] for r in ocen], k)) for _ in range(2000)) if k else [0]
    lepsza = sum(1 for x in malpa if x >= m) / len(malpa)
    ok = m > 0 and lo > 0 and m > wsz
    L = ["Transakcje: %d (uczenie %d na %d sesjach, ocena %d na %d sesjach)" % (
            len(rows), len(ucz), len([d for d in dni if d < granica]), len(ocen), len([d for d in dni if d >= granica])),
         "Wszystkie w ocenie: średnio %+.3fR" % wsz,
         "AI wybrało %d (%.0f%%): średnio %+.3fR [95%%: %+.3f; %+.3f]" % (k, 100 * k / len(ocen), m, lo, hi),
         "Małpa (losowe %d transakcji): mediana %+.3fR; małpa była lepsza od AI w %.0f%% losowań" % (
            k, malpa[len(malpa) // 2], 100 * lepsza),
         "→ %s" % ("ZALICZONE (idzie na papier)" if ok else "NIEZALICZONE")]
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


def zapisz_model():
    """For the shadow variant V9: the same model trained on all sessions so far, applied only to new sessions."""
    import pickle
    from sklearn.ensemble import HistGradientBoostingClassifier
    rows = dane()
    model = HistGradientBoostingClassifier(random_state=0).fit([r["x"] for r in rows], [r["R"] > 0 for r in rows])
    p = sorted(model.predict_proba([r["x"] for r in rows])[:, 1])
    pickle.dump({"model": model, "prog": p[int(0.7 * len(p))], "do": str(max(r["d"] for r in rows))},
                open(os.path.join(HERE, "model.pkl"), "wb"))


def cechy_transakcji(sess, d, t, vix):
    """The same features for one new trade (used by cien.py)."""
    days = sorted(sess); i = days.index(d)
    if i < 10:
        return None
    bs = sess[d]
    hist = sorted(sum(b[5] for b in sess[x][:3]) for x in days[i - 10:i])
    med = hist[len(hist) // 2]
    hi, lo = max(b[2] for b in bs[:3]), min(b[3] for b in bs[:3])
    h, m = map(int, t["time"].split(":"))
    return [(bs[0][1] / sess[days[i - 1]][-1][4] - 1) * 100, sum(b[5] for b in bs[:3]) / med if med else 0,
            (hi - lo) / bs[0][1] * 100, vix if vix is not None else 20.0, (h - 9) * 60 + m - 30, d.weekday(),
            (t["entry"] - t["stop"]) / t["entry"] * 100]


if __name__ == "__main__":
    if "--model" in sys.argv:
        zapisz_model()
    else:
        main()
