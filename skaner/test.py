"""Skanowanie techniczne: czy typowe reguły skanerów dają przewagę? Reguły: skaner/REGULA.md. Wynik: skaner/WYNIKI.md."""
import datetime as dt, json, os, random, statistics as st, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
LISTA_BOTA = ["AAPL", "MSFT", "NVDA", "AMZN", "META", "GOOGL", "TSLA", "AMD", "NFLX", "AVGO", "JPM", "XOM", "COST",
              "LLY", "UNH", "BA", "DIS", "INTC", "PLTR", "COIN"]
SP500 = ["BRK-B", "V", "MA", "WMT", "PG", "JNJ", "HD", "KO", "PEP", "MRK", "ABBV", "CVX", "BAC", "WFC", "CSCO", "ORCL",
         "CRM", "ADBE", "QCOM", "TXN", "IBM", "CAT", "DE", "GE", "HON", "UPS", "NKE", "MCD", "SBUX", "LOW", "TGT",
         "PFE", "TMO", "ABT", "AMGN", "GS", "MS", "C", "T", "VZ"]
KOSZT = 0.001
NAZWY = {"S1": "wybicie na szczyt 52 tygodni z obrotem", "S2": "luka w górę ≥3% z obrotem", "S3": "RSI < 30 (wyprzedanie)",
         "S4": "złoty krzyż 50/200", "S5": "korekta w trendzie (nad 200 dni, RSI < 40)"}


def dane(sym):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=10y&interval=1d" % sym
    for i in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=30).read())["chart"]["result"][0]
            q = d["indicators"]["quote"][0]; adj = d["indicators"]["adjclose"][0]["adjclose"]
            rows = []
            for j, t in enumerate(d["timestamp"]):
                o, c, v, a = q["open"][j], q["close"][j], q["volume"][j], adj[j]
                if None in (o, c, v, a) or c <= 0:
                    continue
                k = a / c   # dividend/split adjustment applied to the open as well
                rows.append((dt.datetime.fromtimestamp(t + 21600, dt.timezone.utc).date().isoformat(), o * k, a, v))
            return rows
        except Exception:
            time.sleep(2 + i)
    return []


def rsi(closes, n=14):
    out = [None] * len(closes)
    if len(closes) <= n:
        return out
    g = [max(closes[i] - closes[i - 1], 0) for i in range(1, len(closes))]
    l = [max(closes[i - 1] - closes[i], 0) for i in range(1, len(closes))]
    ag, al = st.fmean(g[:n]), st.fmean(l[:n])
    for i in range(n, len(closes)):
        if i > n:
            ag = (ag * (n - 1) + g[i - 1]) / n; al = (al * (n - 1) + l[i - 1]) / n
        out[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def sygnaly(rows):
    """{rule: [index of signal day]} from daily rows (date, open, close, volume)."""
    c = [r[2] for r in rows]; o = [r[1] for r in rows]; v = [r[3] for r in rows]
    R = rsi(c)
    sma = lambda n, i: st.fmean(c[i - n + 1:i + 1]) if i >= n - 1 else None
    out = {k: [] for k in NAZWY}; last = {k: -99 for k in NAZWY}
    for i in range(253, len(rows) - 21):
        av20 = st.fmean(v[i - 20:i]) or 1
        s50, s200, p50, p200 = sma(50, i), sma(200, i), sma(50, i - 1), sma(200, i - 1)
        hit = {"S1": c[i] > max(c[i - 252:i]) and v[i] >= 1.5 * av20,
               "S2": o[i] >= 1.03 * c[i - 1] and v[i] >= 2 * av20,
               "S3": R[i] is not None and R[i] < 30,
               "S4": p50 <= p200 and s50 > s200,
               "S5": c[i] > s200 and R[i] is not None and R[i] < 40}
        for k, h in hit.items():
            if h and i - last[k] >= 10:
                out[k].append(i); last[k] = i
    return out


def boot(rows, n=4000, seed=7):
    by = {}
    for ym, x in rows:
        by.setdefault(ym, []).append(x)
    ks = list(by)
    if len(ks) < 6:
        return None, None
    rnd = random.Random(seed); ms = []
    for _ in range(n):
        pick = [by[rnd.choice(ks)] for _ in ks]
        ms.append(sum(map(sum, pick)) / sum(map(len, pick)))
    ms.sort()
    return ms[int(.025 * n)], ms[int(.975 * n) - 1]


def pct(x, d=2):
    return "—" if x is None else ("%+.*f%%" % (d, 100 * x)).replace(".", ",").replace("-", "−")


def main():
    spy = {r[0]: r for r in dane("SPY")}
    wyniki = {k: [] for k in NAZWY}
    syms = LISTA_BOTA + SP500
    uzyte = 0
    for s in syms:
        rows = dane(s)
        if len(rows) < 600:
            continue
        uzyte += 1
        for k, idx in sygnaly(rows).items():
            for i in idx:
                e = rows[i + 1]
                for h in (5, 20):
                    x = rows[i + h]
                    if e[0] in spy and x[0] in spy:
                        ex = (x[2] / e[1] - 1) - (spy[x[0]][2] / spy[e[0]][1] - 1) - KOSZT
                        wyniki[k].append((h, rows[i][0], ex))
    L = ["# Skanowanie techniczne: wyniki (%s)" % dt.date.today().strftime("%d.%m.%Y"), "",
         "Reguły: [REGULA.md](REGULA.md). Spółek: %d, ostatnie 10 lat. Wynik = zwrot ponad SPY po kosztach 0,1%%, "
         "kupno na otwarciu sesji po sygnale." % uzyte, "",
         "| reguła | okres | sygnałów | 5 sesji | 20 sesji | trafność 20 sesji | 95% przedział (20 sesji) | ocena |",
         "|---|---|---|---|---|---|---|---|"]
    ocena = {}
    for k, nazwa in NAZWY.items():
        for okres, f in (("2016–2020", lambda d: d < "2021"), ("od 2021", lambda d: d >= "2021")):
            w5 = [x for h, d, x in wyniki[k] if h == 5 and f(d)]
            w20 = [(d[:7], x) for h, d, x in wyniki[k] if h == 20 and f(d)]
            if not w20:
                continue
            lo, hi = boot(w20)
            ok = okres == "od 2021" and lo is not None and lo > 0
            if okres == "od 2021":
                ocena[k] = ok
            L.append("| %s %s | %s | %d | %s | %s | %d%% | [%s; %s] | %s |" % (
                k, nazwa, okres, len(w20), pct(st.fmean(w5)), pct(st.fmean(x for _, x in w20)),
                round(100 * sum(x > 0 for _, x in w20) / len(w20)), pct(lo), pct(hi),
                ("ZALICZONE" if ok else "NIEZALICZONE") if okres == "od 2021" else "porównanie"))
    L += ["", "Trafność = odsetek sygnałów, po których spółka wypadła lepiej niż SPY. Przedział z losowania całych "
          "miesięcy (sygnały z jednego miesiąca zależą od tego samego rynku).", ""]
    open(os.path.join(HERE, "WYNIKI.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return ocena


if __name__ == "__main__":
    main()
