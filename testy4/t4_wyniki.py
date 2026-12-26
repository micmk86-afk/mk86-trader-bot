"""T4: drift after quarterly earnings (rule: testy4/REGULA.md). EPS from SEC companyfacts (10-Q, 3-month periods), filing date = 'filed'."""
import bisect, importlib.util, json, math, os, statistics as st, time, urllib.request, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(HERE), "youtube", "test.py")); yt = importlib.util.module_from_spec(s); s.loader.exec_module(yt)
SPOLKI = ("AAPL MSFT NVDA AMZN GOOGL META TSLA AMD NFLX ADBE CRM ORCL INTC CSCO QCOM AVGO JPM XOM KO PFE "
          "JNJ WMT PG HD BAC CVX MRK PEP ABT TMO COST MCD DIS NKE TXN IBM HON UNH LLY V").split()
UA = {"User-Agent": "research-bot contact@example.com"}
CACHE = "/tmp/t4_sec"; H = 60


def get(u):
    os.makedirs(CACHE, exist_ok=True); f = os.path.join(CACHE, u.split("/")[-1])
    if not os.path.exists(f):
        open(f, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()); time.sleep(0.25)
    return json.load(open(f))


def zdarzenia(cik):
    f = get("https://data.sec.gov/api/xbrl/companyfacts/CIK%010d.json" % cik)["facts"].get("us-gaap", {})
    pozycje = (f.get("EarningsPerShareDiluted") or f.get("EarningsPerShareBasic") or {}).get("units", {}).get("USD/shares", [])
    kw = {}
    for p in pozycje:
        if "start" not in p:
            continue
        a, b = dt.date.fromisoformat(p["start"]), dt.date.fromisoformat(p["end"])
        if 80 <= (b - a).days <= 100:
            fil = dt.date.fromisoformat(p["filed"])
            if b not in kw or fil < kw[b][1]:
                kw[b] = (p["val"], fil)
    konce = sorted(kw); out = []
    for i, b in enumerate(konce):
        rok_temu = [k for k in konce[:i] if 350 <= (b - k).days <= 380]
        if not rok_temu:
            continue
        zm = kw[b][0] - kw[rok_temu[-1]][0]
        hist = []
        for k in konce[:i]:
            r = [j for j in konce if 350 <= (k - j).days <= 380]
            if r:
                hist.append(kw[k][0] - kw[r[-1]][0])
        hist = hist[-8:]
        if len(hist) >= 8 and st.pstdev(hist) > 0 and (kw[b][1] - b).days < 120:
            out.append({"koniec": b, "filed": kw[b][1], "sue": zm / st.pstdev(hist)})
    return out


def wynik(rows, dni, od, h):
    i = bisect.bisect_right(dni, od)
    if i + h >= len(rows):
        return None
    return rows[i + h][4] / rows[i][1] - 1


if __name__ == "__main__":
    mapa = {v["ticker"]: v["cik_str"] for v in get("https://www.sec.gov/files/company_tickers.json").values()}
    spy = yt.ohlc("SPY"); dspy = [r[0] for r in spy]
    ev = []
    for t in SPOLKI:
        try:
            rows = yt.ohlc(t); dni = [r[0] for r in rows]
            for e in zdarzenia(mapa[t]):
                a = wynik(rows, dni, e["filed"], H); b = wynik(spy, dspy, e["filed"], H)
                if a is not None and b is not None:
                    ev.append(dict(e, spolka=t, nad_spy=a - b))
        except Exception as x:
            print("pomijam", t, type(x).__name__)
    ev.sort(key=lambda e: e["sue"]); n = len(ev); q = n // 5
    dol, gora = ev[:q], ev[-q:]
    # spread per calendar quarter of the filing date (independent periods), then t across quarters
    kw = {}
    for grupa, znak in ((gora, 1), (dol, -1)):
        for e in grupa:
            kw.setdefault((e["filed"].year, (e["filed"].month - 1) // 3), {1: [], -1: []})[znak].append(e["nad_spy"])
    spready = sorted((k, st.fmean(v[1]) - st.fmean(v[-1])) for k, v in kw.items() if v[1] and v[-1])
    xs = [x for _, x in spready]
    def tt(x):
        return st.fmean(x) / (st.stdev(x) / math.sqrt(len(x))) if len(x) > 2 and st.stdev(x) else 0
    h1, h2 = xs[:len(xs) // 2], xs[len(xs) // 2:]
    W = {"zdarzen": n, "od": str(min(e["filed"] for e in ev)), "do": str(max(e["filed"] for e in ev)), "gorny_kwintyl_nad_spy_proc": round(100 * st.fmean(e["nad_spy"] for e in gora), 2),
         "dolny_kwintyl_nad_spy_proc": round(100 * st.fmean(e["nad_spy"] for e in dol), 2), "kwartalow": len(xs),
         "spread_srednio_pkt": round(100 * st.fmean(xs), 2), "t": round(tt(xs), 2),
         "pierwsza_polowa_pkt": round(100 * st.fmean(h1), 2), "druga_polowa_pkt": round(100 * st.fmean(h2), 2)}
    W["zaliczony"] = bool(W["spread_srednio_pkt"] > 0 and W["t"] > 2.9 and W["pierwsza_polowa_pkt"] > 0 and W["druga_polowa_pkt"] > 0)
    print(json.dumps(W, ensure_ascii=False, indent=1))
    json.dump(W, open(os.path.join(HERE, "t4.json"), "w"), ensure_ascii=False, indent=1)
