"""Sklepy w Polsce a giełda: testy T1–T4 z sklepy/REGULA.md. Wynik: sklepy/WYNIKI.md.
python3 sklepy/analiza.py   (kursy z Yahoo; sprzedaż z sklepy/sprzedaz_pl.json, pobieranej przez workflow sklepy)"""
import datetime as dt, json, os, random, statistics as st, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BRANZE = {
    "spożywcze": {"pl": {"DNP.WA": "Dino", "JMT.LS": "Biedronka (Jerónimo Martins)", "EUR.WA": "Eurocash", "ZAB.WA": "Żabka"},
                  "nace": ["G47_FOOD"], "nace_t2": ["G47_FOOD"]},
    "odzież": {"pl": {"LPP.WA": "LPP", "PCO.WA": "Pepco", "VRG.WA": "VRG"},
               "swiat": {"ITX.MC": "Inditex (Zara)", "HM-B.ST": "H&M"}, "nace": ["G47_NFOOD_X_G473"], "nace_t2": ["G47_NFOOD_X_G473"]},
    "elektronika": {"pl": {"ACT.WA": "Action", "ABE.WA": "AB", "CEC.DE": "MediaMarkt (Ceconomy)", "ALE.WA": "Allegro"},
                    "nace": ["G474"], "nace_t2": ["G47_NFOOD_X_G473"]},
}
MIES = ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]
TERAZ = dt.date.today().strftime("%Y-%m")


def miesieczne(sym):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=max&interval=1mo" % sym
    for i in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=30).read())["chart"]["result"][0]
            break
        except Exception:
            time.sleep(2 + i)
    else:
        return {}
    c = d["indicators"]["adjclose"][0]["adjclose"]
    px = {}
    for t, x in zip(d["timestamp"], c):
        if x:
            # Yahoo stamps a month at local midnight; +12 h keeps summer-time months (e.g. October) in their month
            ym = dt.datetime.fromtimestamp(t + 43200, dt.timezone.utc).strftime("%Y-%m")
            if abs(t - d["meta"].get("regularMarketTime", 0)) < 86400:   # the running bar is stamped "now", not at midnight:
                ym = dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m")   # on the 31st, +12 h made it next month
            px[ym] = x   # the last point of a month wins
    px.pop(TERAZ, None)  # the running month is not finished
    ks = sorted(px)
    return {b: px[b] / px[a] - 1 for a, b in zip(ks, ks[1:])}


def poprzedni(ym, n=1):
    y, m = map(int, ym.split("-")); m -= n
    while m < 1:
        m += 12; y -= 1
    return "%d-%02d" % (y, m)


def boot(values_by_year, n=4000, seed=5):
    ys = [v for v in values_by_year.values() if v]
    if len(ys) < 3:
        return None, None, None
    rnd = random.Random(seed); ms = []
    for _ in range(n):
        pick = [rnd.choice(ys) for _ in ys]
        ms.append(st.fmean(x for y in pick for x in y))
    ms.sort()
    return st.fmean(x for y in ys for x in y), ms[int(.025 * n)], ms[int(.975 * n) - 1]


def spearman(a, b):
    ra = {k: r for r, k in enumerate(sorted(a, key=a.get))}
    rb = {k: r for r, k in enumerate(sorted(b, key=b.get))}
    n = len(a); d2 = sum((ra[k] - rb[k]) ** 2 for k in a)
    return 1 - 6 * d2 / (n * (n * n - 1))


def koszyk(syms, ret, bench):
    """Equal-weight basket: raw and excess return per month (only months with at least one stock)."""
    raw, exc = {}, {}
    for ym in sorted({m for s in syms for m in ret[s]}):
        xs = [ret[s][ym] for s in syms if ym in ret[s]]
        bx = [ret[s][ym] - bench(s, ym) for s in syms if ym in ret[s] and bench(s, ym) is not None]
        raw[ym] = st.fmean(xs)
        if bx:
            exc[ym] = st.fmean(bx)
    return raw, exc


def t1(exc):
    ucz = {m: [v for ym, v in exc.items() if ym[:4] <= "2013" and int(ym[5:]) == m] for m in range(1, 13)}
    tst = {m: [v for ym, v in exc.items() if ym[:4] >= "2014" and int(ym[5:]) == m] for m in range(1, 13)}
    if min(len(v) for v in ucz.values()) < 3:
        return None
    mu = {m: st.fmean(v) for m, v in ucz.items()}; mt = {m: st.fmean(v) for m, v in tst.items() if v}
    top = sorted(mu, key=mu.get)[-3:]; bot = sorted(mu, key=mu.get)[:3]
    by_year = {}
    for ym, v in exc.items():
        if ym[:4] >= "2014" and int(ym[5:]) in top + bot:
            by_year.setdefault(ym[:4], {"t": [], "b": []})["t" if int(ym[5:]) in top else "b"].append(v)
    diffs = {y: [st.fmean(d["t"]) - st.fmean(d["b"])] for y, d in by_year.items() if d["t"] and d["b"]}
    m, lo, hi = boot(diffs)
    return {"top": top, "bot": bot, "roznica": m, "ci": (lo, hi), "lat": len(diffs),
            "spearman": spearman(mu, mt) if len(mt) == 12 else None, "zaliczone": bool(lo is not None and lo > 0),
            "profil_ucz": mu, "profil_test": mt}


def r2(raw, bench_raw, sales):
    """T2: hold the basket when y/y sales growth two months back beats its 36-month median, else the benchmark."""
    yy = {ym: sales[ym] / sales[poprzedni(ym, 12)] - 1 for ym in sales if poprzedni(ym, 12) in sales}
    ks = sorted(yy); diffs = {}; on_cnt = n = 0
    for ym in sorted(raw):
        g = poprzedni(ym, 2)
        if g not in yy or ym not in bench_raw:
            continue
        hist = [yy[k] for k in ks if k < g][-36:]
        if len(hist) < 36:
            continue
        on = yy[g] > st.median(hist)
        on_cnt += on; n += 1
        diffs.setdefault(ym[:4], []).append(0.0 if on else bench_raw[ym] - raw[ym])
    m, lo, hi = boot(diffs)
    return {"miesiecy": n, "w_koszyku": on_cnt, "nadwyzka_mies": m, "ci": (lo, hi),
            "zaliczone": bool(lo is not None and lo > 0)} if n else None


def krzywa_stats(rets, years):
    eq = peak = 1.0; dd = 0.0
    for r in rets:
        eq *= 1 + r; peak = max(peak, eq); dd = min(dd, eq / peak - 1)
    return eq ** (1 / years) - 1, dd


def t3(raw):
    ks = sorted(raw); idx = [1.0]
    for k in ks:
        idx.append(idx[-1] * (1 + raw[k]))
    inside, peak, strat = True, idx[0], []
    for i, k in enumerate(ks):
        strat.append(raw[k] if inside else 0.0)
        lvl = idx[i + 1]
        if inside:
            peak = max(peak, lvl)
            if lvl / peak - 1 <= -0.15:
                inside = False
        elif i >= 9 and lvl > st.fmean(idx[i - 8:i + 2]):
            inside, peak = True, lvl
    yrs = len(ks) / 12
    a, b = krzywa_stats([raw[k] for k in ks], yrs), krzywa_stats(strat, yrs)
    return {"trzymanie": a, "stop": b, "od": ks[0],
            "zaliczone": b[1] > a[1] * 2 / 3 and b[0] >= a[0] - 0.01}


def sprzedaz(nace_list):
    p = os.path.join(HERE, "sprzedaz_pl.json")
    if not os.path.exists(p):
        return None, None
    d = json.load(open(p))
    for code in nace_list:
        keys = [k for k in d["serie"] if k.split("|")[0] == code]
        keys.sort(key=lambda k: ("VOL_SLS" not in k, "I21" not in k, k))
        if keys:
            s = {ym: v for ym, v in d["serie"][keys[0]].items() if v is not None}
            return code + " – " + d["etykiety"].get(code, ""), s
    return None, None


def t4(s):
    prof = {m: [] for m in range(1, 13)}
    for y in sorted({k[:4] for k in s}):
        row = {int(k[5:]): v for k, v in s.items() if k[:4] == y}
        if len(row) == 12:
            mean = st.fmean(row.values())
            for m, v in row.items():
                prof[m].append(v / mean - 1)
    prof = {m: st.fmean(v) for m, v in prof.items() if v}
    lata = {}
    for y in sorted({k[:4] for k in s}):
        g = [s[k] / s[poprzedni(k, 12)] - 1 for k in s if k[:4] == y and poprzedni(k, 12) in s]
        if len(g) == 12:
            lata[y] = st.fmean(g)
    return prof, lata


def pct(x, d=1):
    return "—" if x is None else ("%+.*f%%" % (d, 100 * x)).replace(".", ",").replace("-", "−")


def main():
    syms = {s for b in BRANZE.values() for g in ("pl", "swiat") for s in b.get(g, {})}
    ret = {s: miesieczne(s) for s in sorted(syms | {"EWP", "PLN=X", "^STOXX50E"})}
    pln = miesieczne("PLN=X")
    ewp_pln = {ym: (1 + r) * (1 + pln[ym]) - 1 for ym, r in ret["EWP"].items() if ym in pln}
    stoxx = ret["^STOXX50E"]

    def bench(s, ym):
        src = ewp_pln if s.endswith(".WA") else stoxx
        return src.get(ym)

    L = ["# Sklepy w Polsce a giełda: wyniki (%s)" % dt.date.today().strftime("%d.%m.%Y"), "",
         "Reguły: [REGULA.md](REGULA.md), zapisane przed liczeniem. Nadwyżka = zwrot spółki minus zwrot odniesienia "
         "(GPW: MSCI Poland w złotych; zagraniczne: Euro Stoxx 50).", ""]
    podsum = []
    for nazwa, b in BRANZE.items():
        pl = [s for s in b["pl"] if ret[s]]
        raw, exc = koszyk(pl, ret, bench)
        braw = {}
        for ym in raw:
            xs = [bench(s, ym) for s in pl if ym in ret[s] and bench(s, ym) is not None]
            if xs:
                braw[ym] = st.fmean(xs)
        L += ["## %s" % nazwa.capitalize(), "",
              "Spółki: " + ", ".join("%s (od %s)" % (b["pl"][s], min(ret[s])) for s in pl), ""]
        # years
        L.append("| rok | koszyk | odniesienie | nadwyżka |"); L.append("|---|---|---|---|")
        for y in sorted({k[:4] for k in raw}):
            ks = [k for k in raw if k[:4] == y and k in braw]
            if len(ks) >= 10:
                a = 1.0; c = 1.0
                for k in ks:
                    a *= 1 + raw[k]; c *= 1 + braw[k]
                L.append("| %s | %s | %s | %s |" % (y, pct(a - 1), pct(c - 1), pct(a - c)))
        r1 = t1(exc)
        L.append("")
        if r1:
            L += ["**T1 sezonowość akcji** – średnia nadwyżka według miesiąca (lata do 2013 / od 2014):", "",
                  "| " + " | ".join(MIES) + " |", "|" + "---|" * 12,
                  "| " + " | ".join(pct(r1["profil_ucz"][m]) for m in range(1, 13)) + " |",
                  "| " + " | ".join(pct(r1["profil_test"].get(m)) for m in range(1, 13)) + " |", "",
                  "Najlepsze miesiące w nauce: %s, najgorsze: %s. W latach testowych (%d) różnica %s na miesiąc, "
                  "przedział 95%% [%s; %s]. Zgodność profilu między okresami (korelacja rang): %s. **%s**" % (
                      ", ".join(MIES[m - 1] for m in r1["top"]), ", ".join(MIES[m - 1] for m in r1["bot"]), r1["lat"],
                      pct(r1["roznica"], 2), pct(r1["ci"][0], 2), pct(r1["ci"][1], 2),
                      ("%.2f" % r1["spearman"]).replace(".", ",") if r1["spearman"] is not None else "—",
                      "ZALICZONE" if r1["zaliczone"] else "NIEZALICZONE"), ""]
        else:
            L += ["**T1**: za krótka historia przed 2014.", ""]
        etyk, s = sprzedaz(b["nace"])
        r2_ = None
        if s:
            prof, lata = t4(s)
            L += ["**T4 sprzedaż w sklepach** (%s, Eurostat):" % etyk, "",
                  "| " + " | ".join(MIES) + " |", "|" + "---|" * 12,
                  "| " + " | ".join(pct(prof.get(m), 0) for m in range(1, 13)) + " |", "",
                  "Wzrost rok do roku: " + ", ".join("%s %s" % (y, pct(v)) for y, v in lata.items()), ""]
            et2, s2 = sprzedaz(b["nace_t2"])
            if et2 != etyk:
                L.append("T2 na serii zastępczej: %s (od %s)." % (et2, min(s2)))
            r2_ = r2(raw, braw, s2)
            if r2_:
                L += ["**T2 sygnał ze sprzedaży**: %d miesięcy, w koszyku %d. Nadwyżka nad stałym trzymaniem %s na "
                      "miesiąc, przedział 95%% [%s; %s]. **%s**" % (
                          r2_["miesiecy"], r2_["w_koszyku"], pct(r2_["nadwyzka_mies"], 2), pct(r2_["ci"][0], 2),
                          pct(r2_["ci"][1], 2), "ZALICZONE" if r2_["zaliczone"] else "NIEZALICZONE"), ""]
        else:
            L += ["**T2/T4**: brak danych o sprzedaży (sklepy/sprzedaz_pl.json).", ""]
        r3 = t3(raw)
        L += ["**T3 stop 15%%** (od %s): stałe trzymanie %s rocznie, największy spadek %s; ze stopem %s rocznie, "
              "spadek %s. **%s**" % (r3["od"], pct(r3["trzymanie"][0]), pct(r3["trzymanie"][1], 0), pct(r3["stop"][0]),
                                     pct(r3["stop"][1], 0), "ZALICZONE" if r3["zaliczone"] else "NIEZALICZONE"), ""]
        podsum.append((nazwa, r1 and r1["zaliczone"], r2_ and r2_["zaliczone"], r3["zaliczone"]))
        if b.get("swiat"):
            sw = [s for s in b["swiat"] if ret[s]]
            _, e2 = koszyk(sw, ret, bench)
            r1w = t1(e2)
            if r1w:
                L += ["Dla porównania %s: najlepsze miesiące %s, najgorsze %s, w testach różnica %s [%s; %s]. **%s**" % (
                    ", ".join(b["swiat"][s] for s in sw), ", ".join(MIES[m - 1] for m in r1w["top"]),
                    ", ".join(MIES[m - 1] for m in r1w["bot"]), pct(r1w["roznica"], 2), pct(r1w["ci"][0], 2),
                    pct(r1w["ci"][1], 2), "ZALICZONE" if r1w["zaliczone"] else "NIEZALICZONE"), ""]
    L += ["## Kontrola dodatkowa (spoza reguł): czy stop działa też w nowszych latach", "",
          "| branża | od roku | trzymanie: rocznie / największy spadek | stop 15%: rocznie / największy spadek |",
          "|---|---|---|---|"]
    for nazwa, b in BRANZE.items():
        raw, _ = koszyk([s for s in b["pl"] if ret[s]], ret, lambda s, ym: 0.0)
        for od in ("2000", "2010", "2014"):
            r3 = t3({k: v for k, v in raw.items() if k[:4] >= od})
            L.append("| %s | %s | %s / %s | %s / %s |" % (nazwa, od, pct(r3["trzymanie"][0]), pct(r3["trzymanie"][1], 0),
                                                         pct(r3["stop"][0]), pct(r3["stop"][1], 0)))
    L += ["", "Stop zawsze ogranicza spadek do około −40%, ale w spożywczych i odzieży od 2010 r. kosztuje zysk. "
          "W elektronice pomaga głównie dlatego, że MediaMarkt (Ceconomy) latami tracił.", ""]
    L += ["## Podsumowanie", "", "| branża | T1 sezonowość | T2 sprzedaż | T3 stop |", "|---|---|---|---|"]
    f = lambda x: "—" if x is None else ("✅" if x else "❌")
    L += ["| %s | %s | %s | %s |" % (n, f(a), f(b), f(c)) for n, a, b, c in podsum]
    L += ["", "Uwaga: 3 branże × 3 testy to 9 prób; przy 5% szansie przypadku jedno „zaliczone” może pojawić się "
          "samo z siebie. Zaliczony test oznacza tylko kandydata do obserwacji na nowych danych."]
    open(os.path.join(HERE, "WYNIKI.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
