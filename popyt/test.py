"""Google Trends abnormal search interest vs next-month returns (rule: popyt/REGULA.md)."""
import concurrent.futures as cf, importlib.util, json, math, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
US = {"Tesla": "TSLA", "Netflix": "NFLX", "Nvidia": "NVDA", "Microsoft": "MSFT", "Intel": "INTC", "AMD": "AMD", "Boeing": "BA", "Nike": "NKE",
      "Starbucks": "SBUX", "McDonald's": "MCD", "Disney": "DIS", "Pfizer": "PFE", "Coca-Cola": "KO", "Ford": "F", "Walmart": "WMT",
      "Amazon": "AMZN", "Costco": "COST", "Adobe": "ADBE"}
PL = {"CD Projekt": "CDR.WA", "Orlen": "PKN.WA", "PKO BP": "PKO.WA", "KGHM": "KGH.WA", "Dino": "DNP.WA", "CCC": "CCC.WA", "LPP": "LPP.WA",
      "Allegro": "ALE.WA", "XTB": "XTB.WA", "PZU": "PZU.WA", "Budimex": "BDX.WA", "Pekao": "PEO.WA"}


def miesieczne(c):
    last = {}
    for k in sorted(c):
        last[k[:7]] = c[k]
    ms = sorted(last)
    return {b: last[b] / last[a] - 1 for a, b in zip(ms, ms[1:])}


def main():
    grupy = []
    for plik, mapa in (("trends_us.json", US), ("trends_pl.json", PL)):
        T = json.load(open(os.path.join(HERE, plik)))
        with cf.ThreadPoolExecutor(8) as ex:
            R = dict(zip(mapa, ex.map(lambda n: miesieczne(M.get(mapa[n], 1104537600)), mapa)))
        grupy.append((T, R))
    wynik = {}
    for y in range(2006, 2026):
        for mm in range(1, 13):
            m = "%d-%02d" % (y, mm); nxt = "%d-%02d" % (y + (mm == 12), mm % 12 + 1)
            ls, tops = [], []
            for T, R in grupy:
                rows = []
                for n, sv in T.items():
                    prev = ["%d-%02d" % (y - (mm - k <= 0), (mm - k - 1) % 12 + 1) for k in range(1, 13)]
                    if m not in sv or any(p not in sv for p in prev) or nxt not in R.get(n, {}):
                        continue
                    abn = math.log(sv[m] + 1) - math.log(st.fmean(sv[p] for p in prev) + 1)
                    rows.append((abn, R[n][nxt]))
                if len(rows) < 6:
                    continue
                rows.sort(); k = len(rows) // 3
                top = st.fmean(r for _, r in rows[-k:]); bot = st.fmean(r for _, r in rows[:k]); avg = st.fmean(r for _, r in rows)
                ls.append(top - bot - 0.002); tops.append(top - avg)
            if ls:
                wynik[nxt] = (st.fmean(ls), st.fmean(tops))
    x = [v[0] for v in wynik.values()]; rnd = random.Random(2)
    bs = sorted(st.fmean(rnd.choice(x) for _ in x) for _ in range(6000)); lo = bs[int(0.025 * len(bs))]
    a = [v[0] for k, v in wynik.items() if k < "2016"]; b = [v[0] for k, v in wynik.items() if k >= "2016"]
    pod = {"miesiecy": len(x), "srednio_pkt_mies": round(100 * st.fmean(x), 2), "dolna": round(100 * lo, 2), "miesiace_na_plus": round(100 * sum(v > 0 for v in x) / len(x)),
           "2006_2015": round(100 * st.fmean(a), 2), "2016_2025": round(100 * st.fmean(b), 2),
           "gorna_trzecia_vs_srednia_pkt": round(100 * st.fmean(v[1] for v in wynik.values()), 2),
           "zaliczony": st.fmean(x) > 0 and lo > 0 and st.fmean(a) > 0 and st.fmean(b) > 0}
    json.dump({"podsumowanie": pod}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(pod)


if __name__ == "__main__":
    main()
