"""GPW high-dividend top 5 vs equal weight (rule: dywidendy_gpw/REGULA.md)."""
import datetime as dt, importlib.util, json, math, os, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("t", os.path.join(ROOT, "pol50", "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
SYMS = [x for x in t.GRUPY["spolki GPW"].split()]


def dane(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=946684800&period2=1798000000&interval=1d&events=div" % sym
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    q = r["indicators"]["quote"][0]["close"]; adj = r["indicators"]["adjclose"][0]["adjclose"]
    ts = [dt.datetime.utcfromtimestamp(x).date() for x in r["timestamp"]]
    cena = {d: x for d, x in zip(ts, q) if x}; tr = {d: x for d, x in zip(ts, adj) if x}
    div = [(dt.datetime.utcfromtimestamp(int(k)).date(), v["amount"]) for k, v in (r.get("events", {}).get("dividends", {}) or {}).items()]
    time.sleep(0.3)
    return cena, tr, div


def przy(ser, d):
    kk = [k for k in ser if k <= d]; return ser[max(kk)] if kk else None


D = {}
for sy in SYMS:
    try:
        D[sy] = dane(sy)
    except Exception as e:
        print("brak", sy, type(e).__name__)
lata = list(range(2012, 2026))
top, eqw, sklady = [], [], {}
for Y in lata:
    d0, d1 = dt.date(Y, 1, 2), dt.date(Y + 1, 1, 2)
    st_y, wyn = {}, {}
    for sy, (cena, tr, div) in D.items():
        c0, a0, a1 = przy(cena, d0), przy(tr, d0), przy(tr, d1)
        if not (c0 and a0 and a1) or min(cena) > d0 - dt.timedelta(days=370):
            continue
        st_y[sy] = sum(v for d, v in div if d0 - dt.timedelta(days=365) <= d < d0) / c0
        wyn[sy] = a1 / a0 - 1
    if len(wyn) < 8:
        continue
    t5 = sorted(st_y, key=st_y.get, reverse=True)[:5]; sklady[Y] = [(x, round(100 * st_y[x], 1)) for x in t5]
    top.append(st.fmean(wyn[x] for x in t5) - 0.004); eqw.append(st.fmean(wyn.values()))


def cagr(r):
    e = 1.0
    for x in r:
        e *= 1 + x
    return e ** (1 / len(r)) - 1


dl = [a - b for a, b in zip(top, eqw)]; h = len(dl) // 2
tstat = st.fmean(dl) / (st.pstdev(dl) / math.sqrt(len(dl))) if st.pstdev(dl) else 0
W = {"lat": len(top), "top5_dywidenda_rocznie": round(100 * cagr(top), 2), "rowno_15_rocznie": round(100 * cagr(eqw), 2),
     "polowy": [[round(100 * cagr(top[:h]), 2), round(100 * cagr(eqw[:h]), 2)], [round(100 * cagr(top[h:]), 2), round(100 * cagr(eqw[h:]), 2)]],
     "t": round(tstat, 2), "sklady": sklady}
W["zaliczony"] = bool(all(p[0] > p[1] for p in W["polowy"]) and tstat > 2)
json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in W.items() if k != "sklady"})); print(list(sklady.items())[-3:])
