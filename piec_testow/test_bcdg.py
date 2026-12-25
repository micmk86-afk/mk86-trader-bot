"""Tests B, C, D, G (rule: piec_testow/REGULA.md). python3 piec_testow/test_bcdg.py"""
import concurrent.futures as cf, datetime as dt, gzip, json, os, random, statistics as st, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "swieta_skan"))
import test as T  # noqa: E402
LO = 0.0125   # Bonferroni 4 -> 98.75% two-sided lower bound at 0.625%? use one-sided 1.25%


def get(sym, p1, p2=None, iv="1d"):
    p2 = p2 or int(time.time())
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=%s" % (sym.replace("^", "%5E"), p1, p2, iv)
    for _ in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
            q = d["indicators"].get("adjclose", [{}])[0].get("adjclose") or d["indicators"]["quote"][0]["close"]
            return {str(dt.date.fromtimestamp(t)): v for t, v in zip(d["timestamp"], q) if v}
        except Exception:
            time.sleep(2)
    return {}


def boot(v, seed=1):
    rnd = random.Random(seed); bs = sorted(st.fmean(rnd.choice(v) for _ in v) for _ in range(4000)); return bs[int(LO * len(bs))]


def test_b():
    spx, vix, v3 = get("^GSPC", 1136073600), get("^VIX", 1136073600), get("^VIX3M", 1136073600)
    ks = [k for k in sorted(spx) if k in vix and k in v3]
    out = {}
    for od, do in (("2006", "2015"), ("2016", "2025")):
        idx = [i for i, k in enumerate(ks) if od <= k[:4] <= do and i + 20 < len(ks)]
        fwd = {i: spx[ks[i + 20]] / spx[ks[i]] - 1 for i in idx}
        sig = [i for i in idx if vix[ks[i]] > v3[ks[i]]]
        allm = st.fmean(fwd.values())
        # block bootstrap: sample 20-day blocks of signal days
        blocks = {}
        for i in sig:
            blocks.setdefault(i // 20, []).append(fwd[i] - allm)
        bl = list(blocks.values()); rnd = random.Random(2); bs = []
        for _ in range(3000):
            s = [x for _ in bl for x in rnd.choice(bl)]; bs.append(st.fmean(s))
        bs.sort()
        # strategy
        v, hold, inn_until, dni, inn = 1.0, 1.0, -1, 0, False
        for j in range(idx[0], idx[-1]):
            r = spx[ks[j + 1]] / spx[ks[j]] - 1; hold *= 1 + r
            if vix[ks[j]] > v3[ks[j]]:
                inn_until = j + 20
            if j < inn_until:
                if not inn:
                    v *= 0.995; inn = True
                v *= 1 + r; dni += 1
            else:
                if inn:
                    v *= 0.995; inn = False
                v *= 1 + 0.02 / 252
        n = idx[-1] - idx[0]
        out[od + "–" + do] = {"sygnalow_dni": len(sig), "po_sygnale_20s": round(100 * st.fmean(fwd[i] for i in sig), 2), "zwykle_20s": round(100 * allm, 2),
                              "roznica": round(100 * (st.fmean(fwd[i] for i in sig) - allm), 2), "dolna": round(100 * bs[int(LO * len(bs))], 2),
                              "strat_rocznie": round(100 * (v ** (252 / n) - 1), 1), "trzym_rocznie": round(100 * (hold ** (252 / n) - 1), 1),
                              "w_rynku": round(100 * dni / n), "na_dzien_strat": 100 * (v ** (1 / max(dni, 1)) - 1), "na_dzien_trzym": 100 * (hold ** (1 / n) - 1)}
    a, b = out["2006–2015"], out["2016–2025"]
    ok = a["roznica"] > 0 and b["roznica"] > 0 and b["dolna"] > 0 and b["na_dzien_strat"] > b["na_dzien_trzym"]
    return out, ok


def test_c():
    res = {}
    for sym in ("^GSPC", "ACWI"):
        c = get(sym, 946684800, 1767225600); ks = sorted(c); ds = [dt.date.fromisoformat(k) for k in ks]
        pre = set()
        for i in range(len(ds) - 1):
            d = ds[i] + dt.timedelta(days=1)
            while d < ds[i + 1]:
                if d.weekday() < 5:
                    pre.add(i); break
                d += dt.timedelta(days=1)
        r = {i: c[ks[i]] / c[ks[i - 1]] - 1 for i in range(1, len(ks))}
        w = {}
        for od, do in (("2000", "2012"), ("2013", "2025")):
            byY = {}
            for i, x in r.items():
                if od <= ks[i][:4] <= do:
                    byY.setdefault(ks[i][:4], ([], []))[0 if i in pre else 1].append(x)
            a = [x for v in byY.values() for x in v[0]]; b = [x for v in byY.values() for x in v[1]]
            yrs = list(byY); rnd = random.Random(4); bs = []
            for _ in range(3000):
                aa, bb = [], []
                for _ in yrs:
                    p, q = byY[rnd.choice(yrs)]; aa += p; bb += q
                bs.append(st.fmean(aa) - st.fmean(bb))
            bs.sort()
            w[od + "–" + do] = {"dni": len(a), "przed_swietem": round(100 * st.fmean(a), 3), "inne": round(100 * st.fmean(b), 3),
                                "roznica": round(100 * (st.fmean(a) - st.fmean(b)), 3), "dolna": round(100 * bs[int(LO * len(bs))], 3),
                                "trafnosc": round(100 * sum(x > 0 for x in a) / len(a))}
        res[sym] = w
    g = res["^GSPC"]; ok = g["2000–2012"]["roznica"] > 0 and g["2013–2025"]["roznica"] > 0 and g["2013–2025"]["dolna"] > 0
    return res, ok


def test_d():
    m = get("^GSPC", 0, None, "1mo"); ks = sorted(m); out = []
    for i in range(120, len(ks)):
        rel = m[ks[i]] / st.fmean(m[k] for k in ks[i - 120:i])
        f5 = m[ks[i + 60]] / m[ks[i]] - 1 if i + 60 < len(ks) else None
        f10 = m[ks[i + 120]] / m[ks[i]] - 1 if i + 120 < len(ks) else None
        out.append((ks[i], rel, f5, f10))
    def kor(xs, ys):
        mx, my = st.fmean(xs), st.fmean(ys); return sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (len(xs) * st.pstdev(xs) * st.pstdev(ys))
    o5 = [x for x in out if x[2] is not None]; o10 = [x for x in out if x[3] is not None]
    teraz = out[-1]
    def kw(oo, j):
        s = sorted(oo, key=lambda x: x[1]); n = len(s) // 3
        return [round(100 * ((1 + st.fmean(x[j] for x in part)) ** (1 / (5 if j == 2 else 10)) - 1), 1) for part in (s[:n], s[n:2 * n], s[2 * n:])]
    return {"od": ks[0], "korelacja_5l": round(kor([x[1] for x in o5], [x[2] for x in o5]), 2), "korelacja_10l": round(kor([x[1] for x in o10], [x[3] for x in o10]), 2),
            "tercyle_5l_rocznie_tanio_srednio_drogo": kw(o5, 2), "tercyle_10l_rocznie": kw(o10, 3), "teraz": {"data": teraz[0], "cena_do_sredniej_10l": round(teraz[1], 2)},
            "progi_tercyli": [round(sorted(x[1] for x in o5)[len(o5) // 3], 2), round(sorted(x[1] for x in o5)[2 * len(o5) // 3], 2)], "miesiecy": len(o5)}


def test_g():
    data = json.load(gzip.open(os.path.join(ROOT, "swieta_skan", "cache.json.gz"), "rt"))
    etf = set(T.ETF) | {"SPY", "QQQ", "ACWI", "VOO", "IWM", "DIA", "EEM", "EFA", "VTI", "TLT", "IEF", "HYG", "LQD"}
    akcje = {s: c for s, c in data.items() if s not in etf and isinstance(c, dict) and len(c) > 400 and not s.startswith("^")}
    wyn = {}  # (prog, hold) -> list of (month, ret)
    allf = {}  # (hold) -> month -> list of rets
    for s, c in akcje.items():
        ks = sorted(c); px = [c[k] for k in ks]
        me = [i for i in range(252, len(ks)) if i + 1 == len(ks) or ks[i + 1][:7] != ks[i][:7]]
        for i in me:
            mx = max(px[i - 252:i + 1])
            for h in (21, 63, 252):
                if i + h >= len(ks) or px[i] <= 0:
                    continue
                r = px[i + h] / px[i] - 1
                if r > 10:
                    continue   # data glitch guard
                allf.setdefault(h, {}).setdefault(ks[i][:7], []).append(r)
                for prog in (0.4, 0.6):
                    if px[i] <= (1 - prog) * mx:
                        wyn.setdefault((prog, h), []).append((ks[i][:7], r))
    out = {}
    for (prog, h), lst in wyn.items():
        bench = {m: st.fmean(v) for m, v in allf[h].items()}
        for od, do in (("2000", "2012"), ("2013", "2025")):
            byM = {}
            for m, r in lst:
                if od <= m[:4] <= do:
                    byM.setdefault(m, []).append(r - bench[m] - 0.01)
            mm = [st.fmean(v) for v in byM.values()]
            if not mm:
                continue
            out["%d%% pod szczytem, %d sesji, %s" % (prog * 100, h, od + "–" + do)] = {
                "sygnalow": sum(len(v) for v in byM.values()), "nadwyzka_srednio": round(100 * st.fmean(mm), 2), "dolna": round(100 * boot(mm), 2),
                "lepsze_miesiace": round(100 * sum(x > 0 for x in mm) / len(mm))}
    a = out["40% pod szczytem, 63 sesji, 2000–2012"]; b = out["40% pod szczytem, 63 sesji, 2013–2025"]
    ok = a["nadwyzka_srednio"] > 0 and b["nadwyzka_srednio"] > 0 and b["dolna"] > 0
    return out, ok, sorted(akcje)


def lista_teraz(syms):
    p1 = int(time.time()) - 400 * 86400
    with cf.ThreadPoolExecutor(8) as ex:
        dane = dict(zip(syms, ex.map(lambda s: get(s, p1), syms)))
    rows = []
    for s, c in dane.items():
        ks = sorted(c)
        if len(ks) < 200 or ks[-1] < str(dt.date.today() - dt.timedelta(days=10)):
            continue
        last = ks[-253:]; mx = max(c[k] for k in last); p = c[ks[-1]]
        if p <= 0.6 * mx:
            rows.append((s, round(100 * (p / mx - 1)), ks[-1]))
    return sorted(rows, key=lambda r: r[1])


def main():
    b, okb = test_b(); c, okc = test_c(); d = test_d(); g, okg, syms = test_g()
    teraz = lista_teraz(syms)
    json.dump({"B": b, "B_ok": okb, "C": c, "C_ok": okc, "D": d, "G": g, "G_ok": okg, "spadki_teraz": teraz},
              open(os.path.join(HERE, "wynik_bcdg.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"B": b, "B_ok": okb, "C": c, "C_ok": okc, "D": d, "G_ok": okg}, ensure_ascii=False, indent=0))
    for k, v in g.items():
        print(k, v)
    print("Dziś ≥40%% pod szczytem z roku: %d spółek" % len(teraz)); print(teraz[:40])


if __name__ == "__main__":
    main()
