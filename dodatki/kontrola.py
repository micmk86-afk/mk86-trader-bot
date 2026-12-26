"""Post-hoc checks (noted in WYNIKI): D2 vs SPY in PLN (factor ETFs are US-only); D7 tradable after costs?"""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("d", os.path.join(HERE, "test.py"))
import datetime as dt
t = importlib.util.module_from_spec(importlib.util.spec_from_file_location("t", os.path.join(os.path.dirname(HERE), "pol50", "test.py")))
importlib.util.spec_from_file_location("t", os.path.join(os.path.dirname(HERE), "pol50", "test.py")).loader.exec_module(t)
usd = t.yahoo("PLN=X"); spy = t.yahoo("SPY")
ks = sorted(k for k in set(spy) & set(usd) if k >= dt.date(2013, 12, 2)); c = [spy[k] * usd[k] for k in ks]
sz, m = c[0], 0
for v in c:
    sz = max(sz, v); m = min(m, v / sz - 1)
W = {"SPY_zl_od_2013_12": {"rocznie_zl": round(100 * ((c[-1] / c[0]) ** (365.25 / (ks[-1] - ks[0]).days) - 1), 2), "maks_spadek_zl": round(100 * m, 1)}}
for sym, od in (("^GSPC", dt.date(2006, 1, 1)), ("^GDAXI", dt.date(2006, 1, 1))):
    ser = t.yahoo(sym); kk = [k for k in sorted(ser) if k >= od]; cc = [ser[k] for k in kk]
    e, h, w = 1.0, 1.0, False
    for i in range(1, len(kk) - 1):
        dz = sum(1 for j in range(max(0, i - 5), i + 1) if kk[j].month == kk[i].month)
        okno = kk[i + 1].month != kk[i].month or dz <= 3      # day i return belongs to window
        r = cc[i] / cc[i - 1] - 1
        if okno != w:
            e *= 0.999; w = okno
        if okno:
            e *= 1 + r
        h *= 1 + r
    lat = (kk[-1] - kk[0]).days / 365.25
    W[sym + "_handel_tylko_w_oknie_od_2006"] = {"rocznie": round(100 * (e ** (1 / lat) - 1), 2), "trzymanie": round(100 * (h ** (1 / lat) - 1), 2)}
json.dump(W, open(os.path.join(HERE, "kontrola_wynik.json"), "w"), indent=1); print(W)
