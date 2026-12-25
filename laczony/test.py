"""Combined signals test (rule: laczony/REGULA.md). python3 laczony/test.py"""
import concurrent.futures as cf, importlib.util, json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "swieta_skan"))
import test as T  # noqa: E402
s = importlib.util.spec_from_file_location("ew", os.path.join(ROOT, "etf_wszystkie", "test.py"))
E = importlib.util.module_from_spec(s); s.loader.exec_module(E)
CASH, KOSZT = 0.0015, 0.005


def strategia(r, sygn, prog):
    ks = [k for k in sorted(r) if "2013-01" <= k <= "2025-12"]
    w, hold, inn = 1.0, 1.0, False
    for k in ks:
        chce = sum(1 for f in sygn if int(k[5:7]) in f) >= prog
        if chce != inn:
            w *= 1 - KOSZT; inn = chce
        w *= (1 + r[k]) if inn else (1 + CASH)
        hold *= 1 + r[k]
    lat = len(ks) / 12
    return (w ** (1 / lat) - 1) - (hold ** (1 / lat) - 1), w ** (1 / lat) - 1, hold ** (1 / lat) - 1


def main():
    lista = dict(E.WLASNE); lista.update({x: "kraj" for x in E.KRAJE}); lista.update({x: "" for x in T.ETF if x not in lista})
    with cf.ThreadPoolExecutor(8) as ex:
        dane = dict(zip(lista, ex.map(T.yahoo, lista)))
    wyn = {1: [], 2: [], 3: []}; rows = []
    for sym, c in dane.items():
        if not c:
            continue
        r = E.zwroty(E.miesieczne(c))
        is_ = {m: [v for k, v in r.items() if int(k[5:7]) == m and k[:4] <= "2012"] for m in range(1, 13)}
        if not all(len(v) >= 10 for v in is_.values()) or sum(1 for k in r if "2013" <= k[:4] <= "2025") < 150:
            continue
        top3 = set(sorted(is_, key=lambda m: st.fmean(is_[m]), reverse=True)[:3])
        sygn = [top3, {11, 12}, {11, 12, 1, 2, 3, 4}]
        for p in wyn:
            wyn[p].append(strategia(r, sygn, p))
        rows.append((sym, wyn[2][-1]))
    L = []
    for p, v in wyn.items():
        prz = [x[0] for x in v]
        rnd = random.Random(5); bs = sorted(st.fmean(rnd.choice(prz) for _ in prz) for _ in range(5000))
        lo = bs[int(0.025 * len(bs))]
        ok = sum(x > 0 for x in prz) / len(prz) >= 0.6 and st.median(prz) > 0 and lo > 0
        L.append("≥%d sygnał(y): %d ETF-ów, strategia mediana %.1f%%/rok, trzymanie mediana %.1f%%/rok, przewaga mediana %+.1f pkt, bije trzymanie w %d%% ETF-ów, dolna granica %+.1f%s"
                 % (p, len(v), 100 * st.median(x[1] for x in v), 100 * st.median(x[2] for x in v), 100 * st.median(prz),
                    100 * sum(x > 0 for x in prz) / len(prz), 100 * lo, (" → %s" % ("ZALICZONY" if ok else "nie")) if p == 2 else " (opis)"))
    najl = sorted(rows, key=lambda t: -t[1][0])[:5]
    L.append("Najlepsze 5 przy ≥2: " + ", ".join("%s %+.1f" % (s_, 100 * t[0]) for s_, t in najl))
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    json.dump({str(p): [round(100 * x[0], 2) for x in v] for p, v in wyn.items()}, open(os.path.join(HERE, "wynik.json"), "w"))
    print("\n".join(L))


if __name__ == "__main__":
    main()
