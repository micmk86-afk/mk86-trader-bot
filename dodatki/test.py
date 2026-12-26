"""D1, D2, D3, D5, D6, D7 (rule: dodatki/REGULA.md)."""
import datetime as dt, importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("t", os.path.join(ROOT, "pol50", "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
Y = t.yahoo


def mies(ser):
    ks = sorted(ser); out = {}
    for k in ks:
        out[(k.year, k.month)] = ser[k]
    return out


def cagr(eq, n_per_year):
    return (eq[-1] / eq[0]) ** (n_per_year / (len(eq) - 1)) - 1


def tt(d):
    return st.fmean(d) / (st.pstdev(d) / math.sqrt(len(d))) if len(d) > 2 and st.pstdev(d) else 0.0


def d1(syms):
    M = {x: mies(Y(x)) for x in syms}
    wsp = sorted(set.intersection(*[set(m) for m in M.values()]))
    eq_m, eq_r, dl, poprz = [1.0], [1.0], [], set()
    for i in range(13, len(wsp) - 1):
        a, b, c0, c1 = wsp[i - 12], wsp[i - 1], wsp[i], wsp[i + 1]
        mom = sorted(syms, key=lambda x: M[x][b] / M[x][a], reverse=True)[:3]
        r = {x: M[x][c1] / M[x][c0] - 1 for x in syms}
        koszt = 0.001 * len(set(mom) ^ poprz) / 3; poprz = set(mom)
        rm = st.fmean(r[x] for x in mom) - koszt; rr = st.fmean(r.values())
        eq_m.append(eq_m[-1] * (1 + rm)); eq_r.append(eq_r[-1] * (1 + rr)); dl.append(rm - rr)
    h = len(eq_m) // 2
    w = {"od": "%d-%02d" % wsp[13], "momentum_rocznie": round(100 * cagr(eq_m, 12), 2), "rowno_rocznie": round(100 * cagr(eq_r, 12), 2),
         "polowy": [[round(100 * cagr(eq_m[:h + 1], 12), 2), round(100 * cagr(eq_r[:h + 1], 12), 2)], [round(100 * cagr(eq_m[h:], 12), 2), round(100 * cagr(eq_r[h:], 12), 2)]],
         "t": round(tt(dl), 2)}
    w["zaliczony"] = all(p[0] > p[1] for p in w["polowy"]) and w["t"] > 2.7
    return w


usd = Y("PLN=X")


def wpln(sym):
    a = Y(sym); ks = sorted(set(a) & set(usd)); return ks, [a[k] * usd[k] for k in ks]


def d2():
    out = {}
    for x in ("QUAL", "USMV", "MTUM", "VLUE", "ACWI"):
        ks, c = wpln(x); ks2 = [k for k in ks if k >= dt.date(2013, 12, 1)]; i0 = ks.index(ks2[0]); cc = c[i0:]
        sz, m = cc[0], 0
        for v in cc:
            sz = max(sz, v); m = min(m, v / sz - 1)
        out[x] = {"od": ks2[0].isoformat(), "rocznie_zl": round(100 * ((cc[-1] / cc[0]) ** (365.25 / (ks2[-1] - ks2[0]).days) - 1), 2), "maks_spadek_zl": round(100 * m, 1)}
    return out


def plan_wplat(ks, c, dzien_fn, co_ile=1, kwota=125.0):
    """Monthly deposits; buy on the chosen session of the month; quarterly buys accumulate cash."""
    by = {}
    for i, k in enumerate(ks):
        by.setdefault((k.year, k.month), []).append(i)
    mm = sorted(by)
    return mm, by


def okna_wplat(ks, c, wybor, co_ile=1):
    mm, by = plan_wplat(ks, c, None)
    res = []
    for s0 in range(0, len(mm) - 60):
        jedn, gotowka = 0.0, 0.0
        for n, m in enumerate(mm[s0:s0 + 60]):
            gotowka += 125
            if (n + 1) % co_ile == 0:
                i = wybor(by[m]); jedn += gotowka * 0.995 / c[i]; gotowka = 0
        res.append(jedn * c[by[mm[s0 + 59]][-1]] + gotowka)
    return res


def d3():
    ks, c = wpln("ACWI")
    a = okna_wplat(ks, c, lambda ix: ix[0], 1); b = okna_wplat(ks, c, lambda ix: ix[0], 3)
    return {"okien": len(a), "co_miesiac_mediana": round(st.median(a)), "co_kwartal_mediana": round(st.median(b)),
            "roznica_srednio_zl": round(st.fmean(y - x for x, y in zip(a, b)), 1), "kwartal_lepszy_proc_okien": round(100 * sum(y > x for x, y in zip(a, b)) / len(a), 0)}


def d5():
    out = {}
    for nazwa, (ks, c) in (("SPY", (sorted(Y("SPY")), None)), ("ACWI_zl", wpln("ACWI"))):
        if c is None:
            ser = Y("SPY"); c = [ser[k] for k in ks]
        wyb = {"1.": lambda ix: ix[0], "10.": lambda ix: min(ix, key=lambda i: abs(ks[i].day - 10)),
               "20.": lambda ix: min(ix, key=lambda i: abs(ks[i].day - 20)), "ostatni": lambda ix: ix[-1]}
        h = len(ks) // 2; r = {}
        for n, f in wyb.items():
            p1 = okna_wplat(ks[:h], c[:h], f); p2 = okna_wplat(ks[h:], c[h:], f)
            r[n] = [round(st.fmean(p1), 1), round(st.fmean(p2), 1)]
        base = r["1."]
        r["roznice_proc_vs_1"] = {n: [round(100 * (v[0] / base[0] - 1), 2), round(100 * (v[1] / base[1] - 1), 2)] for n, v in r.items() if n != "1."}
        r["zaliczony"] = any(all(x > 0.3 for x in v) for v in r["roznice_proc_vs_1"].values())
        out[nazwa] = r
    return out


def d6():
    out = {}
    wig = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]
    serie = {"SP500": mies(Y("^GSPC")), "DAX": mies(Y("^GDAXI")), "WIG": {(int(k[:4]), int(k[5:])): v for k, v in wig.items()}}
    for n, M in serie.items():
        mm = sorted(M); ec, ez = [1.0], [1.0]
        for i in range(1, len(mm)):
            r = M[mm[i]] / M[mm[i - 1]] - 1; ec.append(ec[-1] * (1 + r))
            ez.append(ez[-1] * ((1 + r) if mm[i][1] in (11, 12, 1, 2, 3, 4) else 1) * (0.999 if mm[i][1] in (5, 11) else 1))
        h = len(ec) // 2
        out[n] = {"od": "%d-%02d" % mm[0], "caly_rok": round(100 * cagr(ec, 12), 2), "zima": round(100 * cagr(ez, 12), 2),
                  "polowy": [[round(100 * cagr(ez[:h + 1], 12), 2), round(100 * cagr(ec[:h + 1], 12), 2)], [round(100 * cagr(ez[h:], 12), 2), round(100 * cagr(ec[h:], 12), 2)]]}
        out[n]["lepsze_obie"] = all(p[0] > p[1] for p in out[n]["polowy"])
    out["zaliczony"] = all(out[n]["lepsze_obie"] for n in serie)
    return out


def d7():
    out = {}
    for sym in ("^GSPC", "^GDAXI", "ETFBW20TR.WA"):
        try:
            ser = Y(sym)
        except Exception as e:
            out[sym] = "brak " + type(e).__name__; continue
        ks = sorted(ser); c = [ser[k] for k in ks]; okno, reszta = [], []
        for i in range(1, len(ks) - 1):
            r = c[i] / c[i - 1] - 1
            ostatni = ks[i + 1].month != ks[i].month
            # day index within month
            dz = sum(1 for j in range(max(0, i - 5), i + 1) if ks[j].month == ks[i].month and ks[j].year == ks[i].year)
            (okno if ostatni or dz <= 3 else reszta).append((i, r))
        def stat(a, b):
            x = [r for _, r in a]; y = [r for _, r in b]
            se = math.sqrt(st.pvariance(x) / len(x) + st.pvariance(y) / len(y)); return round(100 * st.fmean(x), 4), round(100 * st.fmean(y), 4), round((st.fmean(x) - st.fmean(y)) / se, 2)
        h = len(ks) // 2
        a1 = stat([p for p in okno if p[0] < h], [p for p in reszta if p[0] < h]); a2 = stat([p for p in okno if p[0] >= h], [p for p in reszta if p[0] >= h])
        al = stat(okno, reszta)
        out[sym] = {"od": ks[0].isoformat(), "okno_dzien_proc": al[0], "reszta_dzien_proc": al[1], "t": al[2], "polowy_t": [a1[2], a2[2]],
                    "zaliczony": al[2] > 2.7 and a1[0] > a1[1] and a2[0] > a2[1]}
    return out


W = {"D1_kraje": d1("SPY EFA EEM EWJ EWG EWU EWZ EWY EWC".split()), "D1_sektory": d1("XLK XLF XLE XLV XLY XLP XLI XLU XLB".split()),
     "D2_czynniki": d2(), "D3_przewalutowanie": d3(), "D5_dzien_zakupu": d5(), "D6_sprzedaj_w_maju": d6(), "D7_przelom_miesiaca": d7()}
json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
for k, v in W.items():
    print(k, json.dumps(v, ensure_ascii=False))
