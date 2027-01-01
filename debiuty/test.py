"""IPOs of 2025-2026 on US exchanges and the GPW: every company's result and the two paper strategies.
Rule: debiuty/REGULA.md (committed before computing). Information, not investment advice.
python3 debiuty/test.py  → debiuty/tabela.csv, debiuty/wynik.json
"""
import concurrent.futures as cf, csv, datetime as dt, json, math, os, re, statistics as st, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import ochrona, koszty, moc

UA = {"User-Agent": "research-script contact@example.com"}     # generic, as elsewhere in the repo
OD, DO = dt.date(2025, 1, 1), dt.date(2026, 12, 31)
KWARTALY = [(2024, 4)] + [(r, q) for r in (2025, 2026) for q in (1, 2, 3, 4)]
NA_SPOLKE = 1000.0


def sec(url):
    for _ in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except Exception:
            time.sleep(3)
    raise RuntimeError("SEC: " + url)


def kandydaci_usa():
    ciki = {}
    for r, q in KWARTALY:
        try:
            txt = sec("https://www.sec.gov/Archives/edgar/full-index/%d/QTR%d/form.idx" % (r, q)).decode("latin1")
        except RuntimeError:
            continue                      # a quarter not published yet
        for l in txt.splitlines():
            if l.startswith("424B4 "):
                m = re.search(r"\s(\d{3,10})\s+(\d{4}-\d{2}-\d{2})\s", l)
                if m:
                    ciki.setdefault(int(m.group(1)), l[12:74].strip())
        time.sleep(0.2)
    tick = json.loads(sec("https://www.sec.gov/files/company_tickers.json"))
    mapa = {}
    for v in tick.values():
        mapa.setdefault(int(v["cik_str"]), v["ticker"])
    return [(mapa[c], n, c) for c, n in ciki.items() if c in mapa]


def sic(cik):
    try:
        return str(json.loads(sec("https://data.sec.gov/submissions/CIK%010d.json" % cik)).get("sic", ""))
    except Exception:
        return ""


def wykres(sym):
    try:
        r = ochrona.yahoo(sym, "5y", "1d")
    except Exception:
        return None
    try:
        ft = r["meta"].get("firstTradeDate")
        adj = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
        ser = [(dt.datetime.fromtimestamp(t, dt.timezone.utc).date(), c) for t, c in zip(r["timestamp"], adj) if c]
    except (KeyError, IndexError, TypeError):
        return None
    if not ser:
        return None
    pierwszy = dt.datetime.fromtimestamp(ft, dt.timezone.utc).date() if ft else ser[0][0]
    # 1.01.2027 fix: an old company without firstTradeDate got the start of the 5-year window as its "debut";
    # without firstTradeDate, a series starting in the first 3 weeks of the window is treated as old.
    if not ft and (ser[-1][0] - ser[0][0]).days > 5 * 365 - 21:
        return None
    return {"pierwszy": pierwszy, "ser": ser, "waluta": r["meta"].get("currency")}


def cena_w(ser, d):
    """Close on the last session on or before d."""
    p = [c for x, c in ser if x <= d]
    return p[-1] if p else None


def spolka(sym, nazwa, rynek, w, indeks, koszt):
    ser = w["ser"]
    d0, c0 = ser[0]
    dk, ck = ser[-1]
    szczyt, spadek = c0, 0.0
    for _, c in ser:
        szczyt = max(szczyt, c); spadek = max(spadek, 1 - c / szczyt)
    i0, ik = cena_w(indeks, d0), cena_w(indeks, dk)
    wyn = {"rynek": rynek, "ticker": sym, "nazwa": nazwa[:60], "debiut": str(d0), "sesji": len(ser),
           "cena_1_dnia": round(c0, 4), "cena_teraz": round(ck, 4), "waluta": w["waluta"],
           "wynik_proc": round(100 * (ck / c0 - 1), 1), "max_spadek_proc": round(100 * spadek, 1),
           "indeks_proc": round(100 * (ik / i0 - 1), 1) if i0 and ik else None}
    netto_a = (1 - koszt) ** 2 * ck / c0 - 1
    wyn["A_zl"] = round(NA_SPOLKE * netto_a)
    wyn["A_vs_indeks"] = (netto_a - (ik / i0 - 1)) if i0 and ik else None
    if len(ser) >= 22:
        d21, c21 = ser[21]
        i21 = cena_w(indeks, d21)
        netto_b = (1 - koszt) ** 2 * ck / c21 - 1
        wyn["B_zl"] = round(NA_SPOLKE * netto_b)
        wyn["B_vs_indeks"] = (netto_b - (ik / i21 - 1)) if i21 and ik else None
    return wyn


def staty(xs):
    xs = [x for x in xs if x is not None]
    if len(xs) < 3:
        return {"n": len(xs)}
    m, s = st.fmean(xs), st.stdev(xs)
    t = m / (s / math.sqrt(len(xs))) if s else 0.0
    return {"n": len(xs), "srednio_proc": round(100 * m, 1), "mediana_proc": round(100 * st.median(xs), 1),
            "t": round(t, 2), "przewaga": t > 2.9, "werdykt": moc.werdykt(len(xs), m, s)[1]}


def main():
    wyniki = []
    # USA
    kand = kandydaci_usa()
    print("USA kandydaci z 424B4 z tickerem:", len(kand))
    with cf.ThreadPoolExecutor(8) as ex:
        w_usa = dict(zip([k[0] for k in kand], ex.map(lambda k: wykres(k[0]), kand)))
    spy = wykres("SPY")["ser"]
    nowe = [k for k in kand if w_usa.get(k[0]) and OD <= w_usa[k[0]]["pierwszy"] <= DO]
    spac = 0
    for sym, nazwa, cik in nowe:
        if "ACQUISITION" in nazwa.upper() or sic(cik) == "6770":
            spac += 1
            continue
        time.sleep(0.12)
        wyniki.append(spolka(sym, nazwa, "USA", w_usa[sym], spy, koszty.strona("USD", "akcje")))
    # GPW
    gpw = json.load(open(os.path.join(HERE, "..", "gpw", "spolki.json")))["spolki"]
    # deviation from the rule (documented in WYNIKI.md): names from the same list without a Yahoo ticker, mapped by hand
    dopisane = {("DIA.WA", "Diagnostyka S.A. (dopisana ręcznie)"), ("CRQ.WA", "Creotech Quantum S.A. (dopisana ręcznie)")}
    lista = sorted({(v["ticker"], v["nazwa"]) for v in gpw.values()} | dopisane)
    with cf.ThreadPoolExecutor(8) as ex:
        w_gpw = dict(zip([t for t, _ in lista], ex.map(lambda tn: wykres(tn[0]), lista)))
    wig = wykres("ETFBW20TR.WA")["ser"]
    for t, n in lista:
        w = w_gpw.get(t)
        if w and OD <= w["pierwszy"] <= DO:
            wyniki.append(spolka(t, n, "GPW", w, wig, koszty.strona("PLN", "akcje")))
    wyniki.sort(key=lambda x: (x["rynek"], -x["wynik_proc"]))
    podsum = {"spac_pominiete": spac, "usa_kandydaci": len(kand)}
    for rynek in ("USA", "GPW"):
        R = [x for x in wyniki if x["rynek"] == rynek]
        podsum[rynek] = {
            "spolek": len(R),
            "na_plus": sum(x["wynik_proc"] > 0 for x in R),
            "lepiej_od_indeksu": sum(1 for x in R if x["A_vs_indeks"] is not None and x["A_vs_indeks"] > 0),
            "ponizej_polowy_ceny": sum(x["wynik_proc"] <= -50 for x in R),
            "A_razem_zl": sum(x["A_zl"] for x in R), "B_razem_zl": sum(x.get("B_zl", 0) for x in R),
            "A_vs_indeks": staty(x["A_vs_indeks"] for x in R), "B_vs_indeks": staty(x.get("B_vs_indeks") for x in R),
            "mediana_wyniku_proc": round(st.median(x["wynik_proc"] for x in R), 1) if R else None}
    pola = ["rynek", "ticker", "nazwa", "debiut", "sesji", "waluta", "cena_1_dnia", "cena_teraz", "wynik_proc",
            "max_spadek_proc", "indeks_proc", "A_zl", "B_zl"]
    with open(os.path.join(HERE, "tabela.csv"), "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, pola, extrasaction="ignore"); wr.writeheader(); wr.writerows(wyniki)
    json.dump({"podsumowanie": podsum, "spolki": wyniki}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(podsum, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
