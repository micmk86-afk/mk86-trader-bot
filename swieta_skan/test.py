"""Scan of all stocks and ETFs for pre-Christmas winners (rule: swieta_skan/REGULA.md). python3 swieta_skan/test.py"""
import bisect, concurrent.futures as cf, csv, datetime as dt, gzip, json, os, random, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, "cache.json.gz")
ETF = ("XLY XLP XLE XLF XLV XLI XLB XLK XLU XLRE XLC XRT XHB ITB IYT KRE KBE SMH SOXX IBB XBI GDX GDXJ SIL GLD SLV USO UNG DBA "
       "CORN WEAT JO EWJ EWG EWQ EWI EWP EWU EWC EWA EWZ EWW EWY EWT EWH EWS INDA FXI MCHI EPOL TUR EZA ECH RSX VNQ IWM MDY "
       "QQQ DIA EEM EFA TLT IEF HYG LQD").split()
L1, L2 = range(2000, 2013), range(2013, 2026)


def yahoo(sym):
    u = ("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=946684800&period2=1767225600&interval=1d"
         % urllib.request.quote(sym if sym.rsplit(".", 1)[-1] in ("WA", "SW", "L", "DE", "SS", "AS", "MI") else sym.replace(".", "-")))
    for p in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
            adj = d["indicators"].get("adjclose", [{}])[0].get("adjclose") or d["indicators"]["quote"][0]["close"]
            return {str(dt.date.fromtimestamp(t)): x for t, x in zip(d["timestamp"], adj) if x}
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {}
            time.sleep(2 + p)
        except Exception:
            time.sleep(2 + p)
    return {}


_KLUCZE = {}


def okno(ceny, rok, od=(12, 10), do=(12, 24)):
    """Return from the close of the first session on/after `od` to the last session on/before `do` (same year)."""
    k = _KLUCZE.get(id(ceny))
    if k is None or len(k) != len(ceny):
        k = _KLUCZE[id(ceny)] = sorted(ceny)
    i = bisect.bisect_left(k, "%d-%02d-%02d" % (rok, *od))
    j = bisect.bisect_right(k, "%d-%02d-%02d" % (rok, *do)) - 1
    if i >= len(k) or j < 0 or k[i][:4] != str(rok) or k[j][:4] != str(rok) or j <= i:
        return None
    return ceny[k[j]] / ceny[k[i]] - 1


def wczytaj():
    have = json.load(gzip.open(CACHE, "rt")) if os.path.exists(CACHE) else {}
    us = set()
    for r in csv.DictReader(open(os.path.join(ROOT, "przezywalnosc", "sklad.csv"))):
        us |= set(r["tickers"].split(","))
    want = sorted(us) + ETF + ["SPY"]
    brak = [s for s in want if s not in have]
    with cf.ThreadPoolExecutor(8) as ex:
        for s, c in zip(brak, ex.map(yahoo, brak)):
            have[s] = c
    json.dump(have, gzip.open(CACHE, "wt"))
    gpw = {}
    for f in os.listdir(os.path.join(ROOT, "data-gpw")):
        d = json.load(gzip.open(os.path.join(ROOT, "data-gpw", f)))
        gpw[f.split(".")[0] + ".WA"] = {k: (v["close"] if isinstance(v, dict) else v) for k, v in d.items()}
    return have, gpw


def nadwyzki(ceny_all, rynek, od=(12, 10), do=(12, 24)):
    out = {}
    for s, c in ceny_all.items():
        r = {}
        for y in list(L1) + list(L2):
            x, m = okno(c, y, od, do), rynek.get(y)
            if x is not None and m is not None and abs(x) < 1.5:
                r[y] = x - m
        out[s] = r
    return out


def wybierz(nad):
    kand = []
    for s, r in nad.items():
        r1 = [r[y] for y in L1 if y in r]
        if len(r1) >= 10 and sum(v > 0 for v in r1) >= 9:
            kand.append((st.fmean(r1), s))
    return [s for _, s in sorted(kand, reverse=True)[:20]], len(kand)


def main():
    us, gpw = wczytaj()
    spy = {y: okno(us["SPY"], y) for y in list(L1) + list(L2)}
    nad = nadwyzki({s: c for s, c in us.items() if s != "SPY" and c}, spy)
    gpw_sr = {}
    for y in list(L1) + list(L2):
        v = [okno(c, y) for c in gpw.values()]; v = [x for x in v if x is not None]
        gpw_sr[y] = st.fmean(v) if v else None
    nad.update(nadwyzki(gpw, gpw_sr))
    wyb, ile = wybierz(nad)
    # out of sample
    lata = {y: [nad[s][y] - (0.001 if s.endswith(".WA") else 0.001) for s in wyb if y in nad[s]] for y in L2}
    kosz = {y: st.fmean(v) for y, v in lata.items() if v}
    sr = st.fmean(kosz.values()); trafn = sum(v > 0 for v in kosz.values()) / len(kosz)
    rnd = random.Random(1); bs = sorted(st.fmean(rnd.choice(list(kosz.values())) for _ in kosz) for _ in range(5000))
    lo, hi = bs[125], bs[-126]
    real_fx = st.fmean(kosz.values()) - 0.009   # real foreign shares: 1% FX instead of 0.1%
    ok = sr > 0 and lo > 0 and trafn >= 0.6
    # chance control: same count of "sure winners" for random 10-session windows in other months
    rnd = random.Random(2); los = []
    for _ in range(20):
        m = rnd.choice([2, 3, 4, 5, 6, 7, 8, 9, 10]); dz = rnd.randint(1, 14)
        rs = {y: okno(us["SPY"], y, (m, dz), (m, dz + 14)) for y in L1}
        nn = nadwyzki({s: c for s, c in list(us.items()) if s != "SPY" and c}, rs, (m, dz), (m, dz + 14))
        los.append(sum(1 for r in nn.values() if len([y for y in L1 if y in r]) >= 10 and sum(r[y] > 0 for y in L1 if y in r) >= 9))
    wynik = {"instrumentow": sum(1 for r in nad.values() if r), "pewniakow_2000_2012": ile, "pewniakow_losowo_srednio": round(st.fmean(los), 1),
             "wybrane": [{"symbol": s, "sr_2000_2012": round(100 * st.fmean(nad[s][y] for y in L1 if y in nad[s]), 2),
                          "trafnosc_2000_2012": sum(nad[s][y] > 0 for y in L1 if y in nad[s]),
                          "sr_2013_2025": round(100 * st.fmean([nad[s][y] for y in L2 if y in nad[s]] or [0]), 2),
                          "trafnosc_2013_2025": "%d/%d" % (sum(nad[s][y] > 0 for y in L2 if y in nad[s]), len([y for y in L2 if y in nad[s]]))} for s in wyb],
             "koszyk_2013_2025": {str(y): round(100 * v, 2) for y, v in kosz.items()},
             "sr_cfd": round(100 * sr, 2), "przedzial": [round(100 * lo, 2), round(100 * hi, 2)], "trafnosc": round(100 * trafn),
             "sr_prawdziwe_akcje": round(100 * real_fx, 2), "zaliczony": ok}
    json.dump(wynik, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    L = ["Instrumentów z danymi: %d" % wynik["instrumentow"],
         "„Pewniaków” przed świętami w 2000–2012 (≥9 z 13 lat): %d; w losowym oknie innego miesiąca średnio: %.1f" % (ile, st.fmean(los)),
         "20 wybranych i jak poszło im później (nadwyżka nad rynkiem w oknie):"]
    for w in wynik["wybrane"]:
        L.append("  %-8s 2000–2012: %+5.2f%% (%d/13)   2013–2025: %+5.2f%% (%s)" % (w["symbol"], w["sr_2000_2012"], w["trafnosc_2000_2012"], w["sr_2013_2025"], w["trafnosc_2013_2025"]))
    L.append("Koszyk 2013–2025 po kosztach CFD: %+.2f%% na okno, przedział [%+.2f; %+.2f], bije rynek w %d%% lat; prawdziwe akcje: %+.2f%% → %s" % (
        100 * sr, 100 * lo, 100 * hi, 100 * trafn, 100 * real_fx, "ZALICZONY" if ok else "NIEZALICZONY"))
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
