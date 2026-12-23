"""Test dnia decyzji Fed (reguła: fed/REGULA.md). python3 fed/test.py → fed/wynik.txt"""
import datetime as dt, json, os, random, statistics as st, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
KOSZT = 0.0005


def spy():
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/SPY?period1=%d&period2=%d&interval=1d&events=div"
           % (dt.datetime(1993, 6, 1).timestamp(), time.time()))
    d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                          timeout=60).read())["chart"]["result"][0]
    adj = d["indicators"]["adjclose"][0]["adjclose"]
    return {dt.datetime.fromtimestamp(t + 21600, dt.timezone.utc).date(): c for t, c in zip(d["timestamp"], adj) if c}


def przedzial(xs, boots=10000, seed=5):
    rnd = random.Random(seed)
    m = sorted(st.fmean(rnd.choices(xs, k=len(xs))) for _ in range(boots))
    return m[int(.025 * boots)], m[int(.975 * boots) - 1]


def okres(zw, decyzje, od, do):
    fed = [r for d, r in zw.items() if d in decyzje and od <= d.year <= do]
    zwykle = [r for d, r in zw.items() if d not in decyzje and od <= d.year <= do]
    baza = st.fmean(zwykle)
    nadw = [r - baza - KOSZT for r in fed]
    lo, hi = przedzial(nadw)
    return {"n": len(fed), "fed": st.fmean(fed), "zwykly": baza, "po_kosztach": st.fmean(nadw), "lo": lo, "hi": hi,
            "ruch_fed": st.fmean(abs(r) for r in fed), "ruch_zwykly": st.fmean(abs(r) for r in zwykle),
            "trafione": sum(r > 0 for r in fed) / len(fed)}


def main():
    import straznik
    c = spy()
    ok, opis = straznik.dzienne_ok(list(c), 30)
    assert ok, opis
    dni = sorted(c)
    zw = {b: c[b] / c[a] - 1 for a, b in zip(dni, dni[1:])}
    decyzje = {dt.date.fromisoformat(x.strip()) for x in open(os.path.join(HERE, "daty.csv")).readlines()[1:]}
    brak = sorted(d for d in decyzje if d not in zw and d < dni[-1])
    L = ["Dane SPY: " + opis, "Dni decyzji bez notowań: %s" % (brak or "brak"), ""]
    p = lambda x: "%+.3f%%" % (100 * x)
    for nazwa, od, do in [("1994–2011 (okres badania)", 1994, 2011), ("2012–2015", 2012, 2015),
                          ("2016–2026 (OCENA)", 2016, 2026)]:
        r = okres(zw, decyzje, od, do)
        L.append("%s: %d decyzji, dzień decyzji %s, zwykły dzień %s, nadwyżka po kosztach %s [95%%: %s; %s], "
                 "na plusie %.0f%%; średni ruch %s vs zwykle %s" % (
                     nazwa, r["n"], p(r["fed"]), p(r["zwykly"]), p(r["po_kosztach"]), p(r["lo"]), p(r["hi"]),
                     100 * r["trafione"], p(r["ruch_fed"]), p(r["ruch_zwykly"])))
    r = okres(zw, decyzje, 2016, 2026)
    L += ["", "F1: %s" % ("ZALICZONY" if r["po_kosztach"] > 0 and r["lo"] > 0 else "NIEZALICZONY"),
          "F2: ruch w dzień decyzji %.2f× zwykłego" % (r["ruch_fed"] / r["ruch_zwykly"])]
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
