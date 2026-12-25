"""Film releases: buy 20 sessions before, sell 5 after (rule: filmy/REGULA.md). python3 premiery/test.py"""
import importlib.util, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)


def main():
    ev = json.load(open(os.path.join(HERE, "zdarzenia.json")))
    ceny = {t: M.get(t, 1420070400) for t in {e[0] for e in ev} | {"^GSPC", "^GDAXI"}}
    rows = []
    for t, d, nm in ev:
        c = ceny[t]; ks = sorted(c); rk = ceny["^GSPC"]
        i0 = next((i for i, k in enumerate(ks) if k >= d), None)
        if i0 is None or i0 < 20 or i0 + 20 >= len(ks):
            continue
        def r(a, b):
            ka, kb = ks[a], ks[b]
            ra = rk.get(ka) or rk[max(k for k in rk if k <= ka)]; rb = rk.get(kb) or rk[max(k for k in rk if k <= kb)]
            return c[kb] / c[ka] - 1, rb / ra - 1
        a, m = r(i0 - 20, i0 + 5); p, pm = r(i0 - 20, i0); q, qm = r(i0, i0 + 3); f, fm = r(i0, i0 + 20)
        rows.append({"spolka": t, "data": d, "co": nm, "strategia": round(100 * (a - m - 0.01), 1), "przed": round(100 * (p - pm), 1),
                     "po_weekendzie": round(100 * (q - qm), 1), "po20_od_dnia0": round(100 * (f - fm - 0.01), 1)})
    def pod(xs):
        rnd = random.Random(17); bs = sorted(st.fmean(rnd.choice(xs) for _ in xs) for _ in range(5000))
        return {"n": len(xs), "srednio": round(st.fmean(xs), 2), "mediana": round(st.median(xs), 2), "dolna": round(bs[125], 2), "na_plus": round(100 * sum(x > 0 for x in xs) / len(xs))}
    W = {k: pod([r_[k] for r_ in rows]) for k in ("strategia", "przed", "po_weekendzie", "po20_od_dnia0")}
    W["disney_strategia"] = pod([r_["strategia"] for r_ in rows if r_["spolka"] == "DIS"])
    W["disney_po_weekendzie"] = pod([r_["po_weekendzie"] for r_ in rows if r_["spolka"] == "DIS"])
    g = W["strategia"]; ok = g["srednio"] > 0 and g["dolna"] > 0 and g["na_plus"] >= 60
    json.dump({"zdarzenia": rows, "wyniki": W, "zaliczona": ok}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in W.items():
        print(k, v)
    print("→", "ZALICZONA" if ok else "nie")
    for r_ in sorted(rows, key=lambda x: -x["strategia"]):
        print("  %-8s %s %-40s strategia %+6.1f  przed %+6.1f  po %+6.1f" % (r_["spolka"], r_["data"], r_["co"], r_["strategia"], r_["przed"], r_["po_weekendzie"]))


if __name__ == "__main__":
    main()
