"""C2 i C5: rotacja ETF-ów i „kupuj po spadku” na długiej historii (reguły zapisane 23.12.2026, przed liczeniem).

C2 – reguła z paper.py: co miesiąc 3 ETF-y z najlepszym wynikiem 12 mies. (z pominięciem ostatniego miesiąca),
     tylko gdy wynik > 0, inaczej IEF. Koszt 0,1% od każdej zmiany. Porównanie: SPY i 60/40 (SPY/IEF).
     Przechodzi, gdy wynik roczny wyższy niż SPY albo ten sam przy wyraźnie mniejszym spadku (≤ połowa spadku SPY).
C5 – wpłata 500 USD co miesiąc: (a) od razu w SPY; (b) zbieraj w gotówce (oprocentowanie bonów 3-mies., ^IRX)
     i kup całość, gdy SPY jest ≥ 10% pod szczytem z 52 tygodni. Przechodzi, gdy (b) kończy z większą kwotą.
Ceny miesięczne z dywidendami (Yahoo adjclose). Lista ETF-ów dzisiejsza (survivorship: ETF-y, które przetrwały).
"""
import datetime as dt, json, math, statistics, sys, urllib.request

def monthly(sym):
    r = urllib.request.Request("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=max&interval=1mo" % sym,
                               headers={"User-Agent": "Mozilla/5.0"})
    d = json.loads(urllib.request.urlopen(r, timeout=30).read())["chart"]["result"][0]
    adj = d["indicators"].get("adjclose", [{}])[0].get("adjclose") or d["indicators"]["quote"][0]["close"]
    out = {}
    for t, p in zip(d["timestamp"], adj):
        if p:
            day = dt.date.fromtimestamp(t)
            out[(day.year, day.month)] = p
    return out

def dd(eq):
    peak, m = 0, 0
    for v in eq:
        peak = max(peak, v); m = min(m, v / peak - 1)
    return m

def cagr(eq, months):
    return eq[-1] ** (12 / months) - 1

def c2(etfs):
    px = {s: monthly(s) for s in etfs + ["IEF", "SPY"]}
    months = sorted(set.intersection(*[set(px[s]) for s in ["SPY", "IEF"]]))
    eq, eq_spy, eq_6040, hold, rows = [1.0], [1.0], [1.0], [], 0
    for i in range(13, len(months) - 1):
        m, nxt = months[i], months[i + 1]
        mom = {}
        for s in etfs:
            p = px[s]
            if months[i - 1] in p and months[i - 12] in p and nxt in p and m in p:
                mom[s] = p[months[i - 1]] / p[months[i - 12]] - 1
        if len(mom) < 6:
            continue
        ranked = sorted(mom, key=mom.get, reverse=True)
        new = [s for s in ranked[:3] if mom[s] > 0] or ["IEF"]
        changed = len(set(new) ^ set(hold)) / max(1, 2 * len(new))
        ret = statistics.fmean(px[s][nxt] / px[s][m] - 1 for s in new) - 0.001 * changed * 2
        hold = new
        eq.append(eq[-1] * (1 + ret))
        eq_spy.append(eq_spy[-1] * px["SPY"][nxt] / px["SPY"][m])
        eq_6040.append(eq_6040[-1] * (1 + 0.6 * (px["SPY"][nxt] / px["SPY"][m] - 1) + 0.4 * (px["IEF"][nxt] / px["IEF"][m] - 1)))
        rows += 1
        start = start if rows > 1 else m
    return rows, start, months[-1], [(n, cagr(e, rows), dd(e)) for n, e in (("rotacja", eq), ("SPY", eq_spy), ("60/40", eq_6040))]

def c5():
    spy, irx = monthly("SPY"), monthly("^IRX")
    months = sorted(spy)
    inv_a = units_a = 0.0
    units_b = cash = 0.0
    high = []
    buys = 0
    for i, m in enumerate(months):
        p = spy[m]
        high.append(p)
        peak = max(high[-12:])
        rate = (irx.get(m, 0) or 0) / 100 / 12
        cash *= 1 + rate
        units_a += 500 / p
        cash += 500
        if p <= 0.9 * peak and cash > 0:
            units_b += cash / p; cash = 0; buys += 1
    end = spy[months[-1]]
    n = len(months)
    return n, months[0], months[-1], units_a * end, units_b * end + cash, cash, buys, 500 * n

if __name__ == "__main__":
    etfs = [l.strip() for l in open(sys.argv[1] if len(sys.argv) > 1 else "etfs.txt") if l.strip()]
    etfs = [s for s in etfs if s not in ("IEF",)]
    n, a, b, res = c2(etfs)
    print("C2 rotacja: %d miesięcy (%s – %s)" % (n, a, b))
    for name, c, d in res:
        print("  %-8s rocznie %+.1f%%  najgorszy spadek %.1f%%" % (name, 100 * c, 100 * d))
    n, a, b, va, vb, cash, buys, paid = c5()
    print("C5 kupuj po spadku: %d miesięcy (%s – %s), wpłacone %.0f USD" % (n, a, b, paid))
    print("  od razu: %.0f USD | czekaj na −10%%: %.0f USD (w tym gotówka %.0f, zakupów %d)" % (va, vb, cash, buys))
