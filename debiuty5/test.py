"""IPOs of 2022-2026 (USA + GPW): full table, survival estimate, tests H1/H2, winners with news (GDELT).
Rule: debiuty5/REGULA.md (committed before computing). Information, not investment advice.
python3 debiuty5/test.py [--oficjalnie]
"""
import concurrent.futures as cf, csv, datetime as dt, importlib.util, json, math, os, re, statistics as st, sys, time
import urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import koszty, moc, sejf

_s = importlib.util.spec_from_file_location("deb", os.path.join(HERE, "..", "debiuty", "test.py"))
deb = importlib.util.module_from_spec(_s); _s.loader.exec_module(deb)
OD, DO = dt.date(2022, 1, 1), dt.date(2026, 12, 31)
KWARTALY = [(2021, 4)] + [(r, q) for r in range(2022, 2027) for q in (1, 2, 3, 4)]
K_USA, K_GPW = koszty.strona("USD", "akcje"), koszty.strona("PLN", "akcje")


def zgloszenia():
    ciki = {}
    for r, q in KWARTALY:
        try:
            txt = deb.sec("https://www.sec.gov/Archives/edgar/full-index/%d/QTR%d/form.idx" % (r, q)).decode("latin1")
        except RuntimeError:
            continue
        for l in txt.splitlines():
            if l.startswith("424B4 "):
                m = re.search(r"\s(\d{3,10})\s+(\d{4}-\d{2}-\d{2})\s", l)
                if m:
                    ciki.setdefault(int(m.group(1)), l[12:74].strip())
        time.sleep(0.2)
    tick = json.loads(deb.sec("https://www.sec.gov/files/company_tickers.json"))
    mapa = {}
    for v in tick.values():
        mapa.setdefault(int(v["cik_str"]), v["ticker"])
    return ciki, mapa


def firma(cik):
    try:
        j = json.loads(deb.sec("https://data.sec.gov/submissions/CIK%010d.json" % cik))
        return str(j.get("sic", "")), j.get("sicDescription") or ""
    except Exception:
        return "", ""


def tstat(xs):
    xs = [x for x in xs if x is not None]
    if len(xs) < 3:
        return {"n": len(xs)}
    m, s = st.fmean(xs), st.stdev(xs)
    return {"n": len(xs), "srednio_proc": round(100 * m, 1), "mediana_proc": round(100 * st.median(xs), 1),
            "t": round(m / (s / math.sqrt(len(xs))), 2) if s else 0.0, "werdykt": moc.werdykt(len(xs), m, s)[1]}


def welch(a, b):
    ma, mb, va, vb = st.fmean(a), st.fmean(b), st.variance(a), st.variance(b)
    return round((ma - mb) / math.sqrt(va / len(a) + vb / len(b)), 2), round(100 * (ma - mb), 1)


def gdelt(nazwa, dzien):
    q = '"%s"' % re.sub(r"[,.]?\s+(Inc|Ltd|Corp|Corporation|Holdings?|Group|Co|Limited|plc|S\.A)\b.*$", "", nazwa, flags=re.I).strip()
    od = (dzien - dt.timedelta(days=15)).strftime("%Y%m%d000000"); do = (dzien + dt.timedelta(days=15)).strftime("%Y%m%d235959")
    u = "https://api.gdeltproject.org/api/v2/doc/doc?" + urllib.parse.urlencode(
        {"query": q + " sourcelang:english", "mode": "ArtList", "maxrecords": 6, "format": "json", "sort": "HybridRel",
         "startdatetime": od, "enddatetime": do})
    for _ in range(3):
        try:
            j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-script"}), timeout=40).read() or b"{}")
            return q, [(a.get("seendate", "")[:8], a.get("title", "")[:140], a.get("domain", "")) for a in j.get("articles", [])]
        except Exception:
            time.sleep(6)
    return q, []


def main(oficjalnie=False):
    ciki, mapa = zgloszenia()
    bez = [n for c, n in ciki.items() if c not in mapa and "ACQUISITION" not in n.upper()]
    kand = [(mapa[c], n, c) for c, n in ciki.items() if c in mapa]
    with cf.ThreadPoolExecutor(8) as ex:
        w = dict(zip([k[0] for k in kand], ex.map(lambda k: deb.wykres(k[0]), kand)))
    spy = deb.wykres("SPY")["ser"]
    wyniki, spac, opis = [], 0, {}
    for sym, nazwa, cik in kand:
        if not (w.get(sym) and OD <= w[sym]["pierwszy"] <= DO and (w[sym]["ser"][0][0] - w[sym]["pierwszy"]).days <= 10):
            continue
        s, d = firma(cik); time.sleep(0.11)
        if "ACQUISITION" in nazwa.upper() or s == "6770":
            spac += 1
            continue
        x = deb.spolka(sym, nazwa, "USA", w[sym], spy, K_USA); x["branza"] = d; wyniki.append(x); opis[sym] = w[sym]
    gpw = json.load(open(os.path.join(HERE, "..", "gpw", "spolki.json")))["spolki"]
    lista = sorted({(v["ticker"], v["nazwa"]) for v in gpw.values()} | {("DIA.WA", "Diagnostyka S.A. (dopisana ręcznie)"),
                                                                      ("CRQ.WA", "Creotech Quantum S.A. (dopisana ręcznie)")})
    with cf.ThreadPoolExecutor(8) as ex:
        wg = dict(zip([t for t, _ in lista], ex.map(lambda tn: deb.wykres(tn[0]), lista)))
    wig = deb.wykres("ETFBW20TR.WA")["ser"]
    for t, n in lista:
        if wg.get(t) and OD <= wg[t]["pierwszy"] <= DO and (wg[t]["ser"][0][0] - wg[t]["pierwszy"]).days <= 10:
            x = deb.spolka(t, n, "GPW", wg[t], wig, K_GPW); x["branza"] = ""; wyniki.append(x); opis[t] = wg[t]
    # H1, H2
    h1, h2 = [], []
    for x in wyniki:
        ser = opis[x["ticker"]]["ser"]; idx = spy if x["rynek"] == "USA" else wig; k = K_USA if x["rynek"] == "USA" else K_GPW
        c = [v for _, v in ser]; d = [v for v, _ in ser]
        if len(c) >= 505:
            i252, i504 = deb.cena_w(idx, d[252]), deb.cena_w(idx, d[504])
            if i252 and i504:
                h1.append((c[251] / c[0] - 1, (1 - k) ** 2 * c[504] / c[252] - 1 - (i504 / i252 - 1)))
        if len(c) >= 43:
            a, b = deb.cena_w(idx, d[21]), deb.cena_w(idx, d[-1])
            if a and b:
                h2.append((c[21] / c[0] - 1, (1 - k) ** 2 * c[-1] / c[21] - 1 - (b / a - 1)))
    h1.sort(key=lambda p: p[0]); h2.sort(key=lambda p: p[0])
    piata1 = max(1, len(h1) // 5); piata2 = max(1, len(h2) // 5)
    test_h1 = tstat([p[1] for p in h1[-piata1:]]); test_h1["wszyscy"] = tstat([p[1] for p in h1])
    t2, r2 = welch([p[1] for p in h2[-piata2:]], [p[1] for p in h2[:piata2]]) if len(h2) >= 10 else (None, None)
    test_h2 = {"n": len(h2), "gora_minus_dol_proc": r2, "t_welch": t2,
               "gora": tstat([p[1] for p in h2[-piata2:]]), "dol": tstat([p[1] for p in h2[:piata2]])}
    # winners + news
    wyniki.sort(key=lambda x: -x["wynik_proc"])
    zw = []
    for x in wyniki[:10]:
        ser = opis[x["ticker"]]["ser"]; c = [v for _, v in ser]; d = [v for v, _ in ser]
        ip = max(range(len(c)), key=lambda i: c[i])
        ruch = max(range(5, len(c)), key=lambda i: c[i] / c[i - 5]) if len(c) > 6 else 0
        q, art = gdelt(x["nazwa"], d[ruch]); time.sleep(5)
        zw.append({"ticker": x["ticker"], "nazwa": x["nazwa"], "branza": x.get("branza", ""), "debiut": x["debiut"],
                   "wynik_proc": x["wynik_proc"], "dni_do_szczytu": (d[ip] - d[0]).days, "szczyt_x": round(c[ip] / c[0], 1),
                   "od_szczytu_proc": round(100 * (c[-1] / c[ip] - 1), 1), "najwiekszy_ruch_5d": str(d[ruch]),
                   "ruch_5d_proc": round(100 * (c[ruch] / c[ruch - 5] - 1)), "zapytanie": q, "wiadomosci": art})
    podsum = {"zgloszen_424B4": len(ciki), "bez_tickera_dzis_bez_spac": len(bez), "spac_pominiete": spac}
    for rynek in ("USA", "GPW"):
        R = [x for x in wyniki if x["rynek"] == rynek]
        lata = {}
        for x in R:
            lata.setdefault(x["debiut"][:4], []).append(x)
        podsum[rynek] = {"spolek": len(R), "na_plus": sum(x["wynik_proc"] > 0 for x in R),
                         "lepiej_od_indeksu": sum(1 for x in R if x["A_vs_indeks"] and x["A_vs_indeks"] > 0),
                         "minus_90_i_wiecej": sum(x["wynik_proc"] <= -90 for x in R),
                         "razem_zl": sum(x["A_zl"] for x in R), "wlozone_zl": 1000 * len(R),
                         "mediana_proc": round(st.median(x["wynik_proc"] for x in R), 1) if R else None,
                         "wg_roku": {r: {"n": len(v), "na_plus": sum(x["wynik_proc"] > 0 for x in v), "razem_zl": sum(x["A_zl"] for x in v),
                                         "mediana_proc": round(st.median(x["wynik_proc"] for x in v), 1)} for r, v in sorted(lata.items())}}
    pola = ["rynek", "ticker", "nazwa", "branza", "debiut", "sesji", "waluta", "cena_1_dnia", "cena_teraz", "wynik_proc",
            "max_spadek_proc", "indeks_proc", "A_zl", "B_zl"]
    with open(os.path.join(HERE, "tabela.csv"), "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, pola, extrasaction="ignore"); wr.writeheader(); wr.writerows(wyniki)
    out = {"podsumowanie": podsum, "H1": test_h1, "H2": test_h2, "zwyciezcy": zw}
    json.dump(out, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if oficjalnie:
        sejf.otworz("debiuty5: H1 zwycięzcy roku, H2 pierwszy miesiąc (debiuty 2022-2026)", "debiuty5/REGULA.md", [OD], [0])


if __name__ == "__main__":
    main("--oficjalnie" in sys.argv)
