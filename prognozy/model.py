"""Walk-forward direction forecasting (rule: prognozy/REGULA.md). Shared by the study and the daily live job."""
import datetime as dt, json, math, os, time, urllib.request
import numpy as np

RYNKI = ["SPY", "QQQ", "ACWI", "^GDAXI", "ETFBW20TR.WA", "BTC-USD", "ETH-USD", "GLD", "EURPLN=X", "PLN=X"]
USA = {"SPY", "QQQ", "ACWI", "GLD"}
HORYZONTY = [1, 5, 21]


def pobierz(sym, cache=None):
    if cache:
        f = os.path.join(cache, sym.replace("^", "_").replace("=", "_") + ".json")
        if os.path.exists(f) and time.time() - os.path.getmtime(f) < 6 * 3600:
            return [(dt.date.fromisoformat(d), x) for d, x in json.load(open(f))]
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=631152000&period2=%d&interval=1d" % (
        sym.replace("^", "%5E").replace("=", "%3D"), int(time.time()) + 86400)
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    c = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
    out = [(dt.datetime.utcfromtimestamp(t).date(), x) for t, x in zip(r["timestamp"], c) if x]
    if cache:
        os.makedirs(cache, exist_ok=True); json.dump([(d.isoformat(), x) for d, x in out], open(f, "w"))
    return out


def cechy(ser, vix=None):
    """-> dates, X (n x k), closes. Row i uses only data up to day i."""
    d = [a for a, _ in ser]; c = np.array([b for _, b in ser], float)
    vx = dict(vix) if vix else None
    rows, ks = [], []
    lr = np.diff(np.log(c), prepend=np.nan)
    for i in range(260, len(c)):
        r = [c[i] / c[i - n] - 1 for n in (1, 5, 21, 63, 252)]
        v = np.nanstd(lr[i - 19:i + 1]) * math.sqrt(252)
        s50, s200 = c[i - 49:i + 1].mean(), c[i - 199:i + 1].mean()
        g = np.diff(c[i - 14:i + 1]); up, dn = g[g > 0].sum(), -g[g < 0].sum()
        rsi = 100 - 100 / (1 + up / dn) if dn > 0 else 100.0
        row = r + [v, c[i] / s50 - 1, c[i] / s200 - 1, rsi / 100] + [1.0 if d[i].weekday() == k else 0.0 for k in range(4)]
        if vx is not None:
            row.append(vx.get(d[i], np.nan) if d[i] in vx else np.nan)
        rows.append(row); ks.append(i)
    X = np.array(rows, float)
    if vx is not None:   # forward-fill VIX gaps
        col = X[:, -1]
        for j in range(1, len(col)):
            if np.isnan(col[j]):
                col[j] = col[j - 1]
        X[:, -1] = np.nan_to_num(col, nan=20.0)
    return [d[i] for i in ks], X, c[ks[0]:], ks[0]


def model():
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    return make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=500))
