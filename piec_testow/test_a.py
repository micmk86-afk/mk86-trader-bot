"""Test A: insider cluster buys (rule: piec_testow/REGULA.md). Needs insider_P.csv from sec_pobierz.py. python3 piec_testow/test_a.py"""
import collections, concurrent.futures as cf, csv, datetime as dt, importlib.util, json, os, random, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("m", os.path.join(HERE, "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)


def data(x):
    x = x[:11]
    try:
        return dt.date.fromisoformat(x[:10])
    except ValueError:
        return dt.datetime.strptime(x, "%d-%b-%Y").date()


def zdarzenia():
    by = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(HERE, "insider_P.csv"))):
        t = r["ticker"].strip().upper()
        if not t or t in ("NONE", "N/A", "NA") or not t.replace(".", "").replace("-", "").isalpha():
            continue
        try:
            by[t].append((data(r["filing_date"]), r["owner_cik"], float(r["value_usd"])))
        except ValueError:
            continue
    ev = []
    for t, lst in by.items():
        lst.sort(); last = None
        for d, _, _ in lst:
            win = [x for x in lst if d - dt.timedelta(days=30) <= x[0] <= d]
            if len({x[1] for x in win}) >= 3 and sum(x[2] for x in win) >= 1e5 and (last is None or (d - last).days > 91):
                ev.append((t, d)); last = d
    return ev


def main():
    ev = zdarzenia()
    tick = sorted({t for t, _ in ev})
    p1 = int(dt.datetime(2015, 12, 1).timestamp())
    with cf.ThreadPoolExecutor(8) as ex:
        ceny = dict(zip(tick, ex.map(lambda t: M.get(t.replace(".", "-"), p1), tick)))
    spy = M.get("SPY", p1)
    wyn = {63: [], 126: []}; brak = 0
    for t, d in ev:
        c = ceny.get(t) or {}
        ks = sorted(k for k in c if k > str(d))
        if len(ks) < 127:
            brak += 1; continue
        for h in wyn:
            a, b = ks[0], ks[h]
            if a not in spy or b not in spy:
                continue
            r = c[b] / c[a] - 1
            if r > 5:
                continue   # data glitch guard
            wyn[h].append((str(d)[:7], r - (spy[b] / spy[a] - 1) - 0.01))
    out = {}
    for h, lst in wyn.items():
        for nm, od, do in (("2016–2020", "2016", "2020"), ("2021–2025", "2021", "2025"), ("całość", "2016", "2025")):
            byM = collections.defaultdict(list)
            for m, x in lst:
                if od <= m[:4] <= do:
                    byM[m].append(x)
            mm = [st.fmean(v) for v in byM.values()]
            allx = [x for v in byM.values() for x in v]
            rnd = random.Random(7); keys = list(byM); bs = []
            for _ in range(4000):
                smp = [x for _ in keys for x in byM[rnd.choice(keys)]]; bs.append(st.fmean(smp))
            bs.sort()
            out["%d sesji, %s" % (h, nm)] = {"zdarzen": len(allx), "nadwyzka_srednio": round(100 * st.fmean(allx), 2), "mediana": round(100 * st.median(allx), 2),
                                             "dolna": round(100 * bs[int(0.0125 * len(bs))], 2), "lepsze_od_SPY": round(100 * sum(x > 0 for x in allx) / len(allx)),
                                             "miesiecy": len(mm)}
    ok = out["63 sesji, 2016–2020"]["nadwyzka_srednio"] > 0 and out["63 sesji, 2021–2025"]["nadwyzka_srednio"] > 0 and out["63 sesji, całość"]["dolna"] > 0
    json.dump({"zdarzen": len(ev), "bez_cen": brak, "wyniki": out, "zaliczony": ok}, open(os.path.join(HERE, "wynik_a.json"), "w"), ensure_ascii=False, indent=1)
    print("zdarzeń %d, bez cen %d" % (len(ev), brak))
    for k, v in out.items():
        print(k, v)
    print("→", "ZALICZONY" if ok else "nie")


if __name__ == "__main__":
    main()
