"""Momentum, low volatility and earnings drift (rule: czynniki/REGULA.md). python3 czynniki/test.py → wynik.txt"""
import bisect, concurrent.futures as cf, csv, datetime as dt, importlib.util, json, os, statistics as st, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sk", os.path.join(os.path.dirname(HERE), "skaner", "test.py"))
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
KOSZT, OD, DO = 0.001, "2017-01", "2026-11"
CACHE = os.environ.get("CZYNNIKI_CACHE", os.path.join(HERE, ".cache"))
UA = {"User-Agent": "research-script contact@example.com"}


def sklady():
    rows = [(r["date"], set(r["tickers"].split(","))) for r in csv.DictReader(
        open(os.path.join(os.path.dirname(HERE), "przezywalnosc", "sklad.csv"))) if r["date"] >= "2015-12-01"]
    return rows


def sklad_na(rows, d):
    i = bisect.bisect_right([r[0] for r in rows], d) - 1
    return rows[i][1]


def ceny(tickers):
    os.makedirs(CACHE, exist_ok=True)
    plik = os.path.join(CACHE, "ceny.json")
    have = json.load(open(plik)) if os.path.exists(plik) else {}
    brak = [t for t in tickers if t not in have]
    with cf.ThreadPoolExecutor(8) as ex:
        for t, r in zip(brak, ex.map(lambda s: sk.dane(s.replace(".", "-")), brak)):
            have[t] = r
    json.dump(have, open(plik, "w"))
    return {t: have[t] for t in tickers}


def boot_mies(rows):
    return sk.boot(rows)


def wynik(nazwa, rows):
    """rows: [(yyyy-mm, excess)] → line and pass flag."""
    m = st.fmean(x for _, x in rows); lo, hi = boot_mies(rows)
    druga = [x for ym, x in rows if ym >= "2022-01"]
    m2 = st.fmean(druga) if druga else float("nan")
    ok = m > 0 and lo is not None and lo > 0 and m2 > 0
    return ok, "%s: %d obs., średnio %+.2f%% ponad porównanie [95%%: %+.2f%%; %+.2f%%], 2022–2026: %+.2f%% → %s" % (
        nazwa, len(rows), 100 * m, 100 * lo, 100 * hi, 100 * m2, "ZALICZONE" if ok else "NIEZALICZONE")


def miesieczne(sk_rows, dane, spy_dates):
    """F1 and F2: monthly portfolios against the equal-weight universe."""
    konce = {}
    for d in spy_dates:
        konce[d[:7]] = d   # last session of each month
    ms = sorted(konce)
    idx = {t: {r[0]: i for i, r in enumerate(rows)} for t, rows in dane.items()}
    out = {"F1": [], "F2": []}; dd = {"F2": [1.0], "U": [1.0]}; stary = {"F1": set(), "F2": set()}
    for a, b in zip(ms, ms[1:]):
        if not (OD <= a < DO):
            continue
        da, db = konce[a], konce[b]
        uni = []
        for t in sklad_na(sk_rows, da):
            rows = dane.get(t) or []
            ia, ib = idx.get(t, {}).get(da), idx.get(t, {}).get(db)
            if ia is None or ib is None or ia < 260:
                continue
            c = [r[2] for r in rows]
            mom = c[ia - 21] / c[ia - 252] - 1
            zw = [c[k] / c[k - 1] - 1 for k in range(ia - 251, ia + 1)]
            uni.append((t, mom, st.pstdev(zw), c[ib] / c[ia] - 1))
        if len(uni) < 100:
            continue
        rU = st.fmean(x[3] for x in uni); n = len(uni) // 10
        for f, klucz, rev in (("F1", lambda x: x[1], True), ("F2", lambda x: x[2], False)):
            top = sorted(uni, key=klucz, reverse=rev)[:n]
            nowy = {x[0] for x in top}
            zmiana = 1.0 if not stary[f] else len(nowy - stary[f]) / n
            r = st.fmean(x[3] for x in top) - 2 * KOSZT * zmiana
            stary[f] = nowy
            out[f].append((a, r - rU))
            if f == "F2":
                dd["F2"].append(dd["F2"][-1] * (1 + r)); dd["U"].append(dd["U"][-1] * (1 + rU))
    spadek = lambda s: min(x / max(s[:i + 1]) - 1 for i, x in enumerate(s))
    return out, spadek(dd["F2"]), spadek(dd["U"]), dd["F2"][-1], dd["U"][-1]


def get(u):
    for k in range(4):
        try:
            time.sleep(0.12)
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(3 * (k + 1))
        except Exception:
            time.sleep(3 * (k + 1))
    return None


def eps_sec(tickers):
    plik = os.path.join(CACHE, "eps.json")
    if os.path.exists(plik):
        return json.load(open(plik))
    mapa = {v["ticker"].replace("-", "."): v["cik_str"] for v in json.loads(get("https://www.sec.gov/files/company_tickers.json")).values()}
    out = {}
    for t in tickers:
        cik = mapa.get(t)
        if not cik:
            continue
        js = get("https://data.sec.gov/api/xbrl/companyconcept/CIK%010d/us-gaap/EarningsPerShareDiluted.json" % cik)
        if not js:
            continue
        q = {}
        for e in json.loads(js)["units"].get("USD/shares", []):
            if e.get("form") != "10-Q" or "start" not in e:
                continue
            dni = (dt.date.fromisoformat(e["end"]) - dt.date.fromisoformat(e["start"])).days
            if not 80 <= dni <= 100:
                continue
            if e["end"] not in q or e["filed"] < q[e["end"]][1]:   # the first filing, as known then
                q[e["end"]] = (e["val"], e["filed"])
        out[t] = sorted((k, v[0], v[1]) for k, v in q.items())
    json.dump(out, open(plik, "w"))
    return out


def pead(eps, dane, spy):
    spy_d = [r[0] for r in spy]; spy_i = {r[0]: i for i, r in enumerate(spy)}
    zdarzenia = []
    for t, q in eps.items():
        for i, (end, val, filed) in enumerate(q):
            e0 = dt.date.fromisoformat(end)
            prev = [x for x in q[:i] if 345 <= (e0 - dt.date.fromisoformat(x[0])).days <= 385]
            if not prev:
                continue
            roznice = []
            for j in range(i):
                ej = dt.date.fromisoformat(q[j][0])
                pj = [x for x in q[:j] if 345 <= (ej - dt.date.fromisoformat(x[0])).days <= 385]
                if pj:
                    roznice.append(q[j][1] - pj[-1][1])
            roznice = roznice[-8:]
            if len(roznice) < 4 or st.pstdev(roznice) == 0:
                continue
            zdarzenia.append((t, end, filed, (val - prev[-1][1]) / st.pstdev(roznice)))
    kw = lambda end: end[:4] + "Q%d" % ((int(end[5:7]) - 1) // 3 + 1)
    progi = {}
    for k in {kw(z[1]) for z in zdarzenia}:
        s = sorted(z[3] for z in zdarzenia if kw(z[1]) == k)
        progi[k] = s[int(0.9 * len(s))] if len(s) >= 50 else None
    rows = []
    idx = {t: {r[0]: i for i, r in enumerate(v)} for t, v in dane.items() if v}
    for t, end, filed, sue in zdarzenia:
        p = progi.get(kw(end))
        if p is None or sue < p or t not in idx:
            continue
        k = bisect.bisect_right(spy_d, filed)   # next session after the filing date
        if k + 60 >= len(spy_d):
            continue
        a, b = spy_d[k], spy_d[k + 60]
        if a[:7] < OD or a[:7] > DO or a not in idx[t] or b not in idx[t]:
            continue
        ra = dane[t][idx[t][a]]; rb = dane[t][idx[t][b]]
        r = rb[2] / ra[1] - 1 - (spy[spy_i[b]][2] / spy[spy_i[a]][1] - 1) - 2 * KOSZT
        rows.append((a[:7], r))
    return rows, len(zdarzenia)


def main():
    rows = sklady()
    wszystkie = sorted(set().union(*[r[1] for r in rows if r[0] >= "2016-01-01"]))
    dane = ceny(wszystkie)
    spy = sk.dane("SPY")
    brak = [t for t in wszystkie if len(dane[t]) < 300]
    L = ["Spółki w S&P 500 w latach 2016–2026: %d; bez danych w Yahoo (wycofane, przejęte): %d (%.0f%%)" % (
        len(wszystkie), len(brak), 100 * len(brak) / len(wszystkie))]
    out, dd2, ddu, k2, ku = miesieczne(rows, dane, [r[0] for r in spy])
    oks = {}
    for f, nazwa in (("F1", "F1 momentum 12–1"), ("F2", "F2 niska zmienność")):
        oks[f], line = wynik(nazwa, out[f]); L.append(line)
    L.append("   F2 opis: najgorszy spadek %.0f%% (wszystkie spółki %.0f%%); 1 zł → %.2f zł (wszystkie %.2f zł)" % (
        100 * dd2, 100 * ddu, k2, ku))
    eps = eps_sec(wszystkie)
    pr, n = pead(eps, dane, spy)
    oks["F3"], line = wynik("F3 dryf po wynikach (SUE top 10%, 60 sesji, minus SPY)", pr)
    L.append(line); L.append("   F3: spółek z danymi EPS w SEC: %d, niespodzianek: %d" % (len(eps), n))
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
