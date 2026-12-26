"""Post-hoc scrutiny of F3: other markets (not in the rule), costs, constant-exposure control, cash interest."""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)


def calmar(eq):
    yrs = len(eq) / 252; cagr = eq[-1] ** (1 / yrs) - 1; pk = mdd = 0
    for x in eq:
        pk = max(pk, x); mdd = max(mdd, 1 - x / pk)
    return cagr, mdd, (cagr / mdd if mdd else 0)


W = {}
for sym in ("QQQ", "SPY", "IWM", "EEM", "^GDAXI", "^N225", "^FTSE", "^GSPC", "EWJ", "EFA"):
    try:
        rows = t.ohlc(sym)
    except Exception as e:
        print("brak", sym, e); continue
    c = [r[4] for r in rows]; pref = [0.0]
    for x in c:
        pref.append(pref[-1] + x)
    def sma(n, i):
        return (pref[i + 1] - pref[i - n + 1]) / n
    es, eb, wagi, prev = [1.0], [1.0], [], 0
    for i in range(200, len(c) - 1):
        w = sum(1 / 3 for n in (50, 150, 200) if c[i] > sma(n, i)); wagi.append(w)
        r = c[i + 1] / c[i] - 1; cost = abs(w - prev) * 0.001; prev = w
        es.append(es[-1] * (1 + w * r + (1 - w) * 0.02 / 252 - cost)); eb.append(eb[-1] * (1 + r))
    avg = sum(wagi) / len(wagi); ek = [1.0]
    for i in range(200, len(c) - 1):
        ek.append(ek[-1] * (1 + avg * (c[i + 1] / c[i] - 1) + (1 - avg) * 0.02 / 252))
    h = len(es) // 2; wyn = []
    for a, b in ((0, h), (h, len(es))):
        f = [calmar([x / L[a] for x in L[a:b]]) for L in (es, eb, ek)]
        wyn.append({"strategia": [round(100 * f[0][0], 1), round(100 * f[0][1], 1), round(f[0][2], 2)],
                    "trzymanie": [round(100 * f[1][0], 1), round(100 * f[1][1], 1), round(f[1][2], 2)],
                    "staly_udzial": [round(100 * f[2][0], 1), round(100 * f[2][1], 1), round(f[2][2], 2)],
                    "lepszy_od_trzymania": f[0][2] > f[1][2], "lepszy_od_stalego": f[0][2] > f[2][2]})
    W[sym] = {"od": rows[200][0].isoformat(), "sredni_udzial_akcji": round(avg, 2), "polowy": wyn}
    print(sym, json.dumps(W[sym]))
json.dump(W, open(os.path.join(HERE, "kontrola_f3.json"), "w"), indent=1)
