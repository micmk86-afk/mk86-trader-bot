"""K7: inverted yield curve (TNX < IRX) and a >=20% SPY drawdown within 24 months (rule: krach/REGULA.md, dopisek 2)."""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("k", os.path.join(HERE, "test.py")); k = importlib.util.module_from_spec(s); s.loader.exec_module(k)
spy, tnx, irx = k.yahoo("SPY"), k.yahoo("%5ETNX"), k.yahoo("%5EIRX")
d = sorted(set(spy) & set(tnx) & set(irx)); c = [spy[x] for x in d]; r = [tnx[x] - irx[x] for x in d]
H = 504


def krach_w(i):
    sz = max(c[:i + 1]); return any(c[j] <= 0.8 * max(sz, max(c[i:j + 1])) for j in range(i, min(i + H, len(c))))


sr = [sum(r[i - 19:i + 1]) / 20 for i in range(19, len(r))]
ep, odw = [], False
for n, v in enumerate(sr):
    i = n + 19
    if v < 0 and not odw:
        odw = True
        if i + H < len(c):
            ep.append(i)
    elif v > 0.25:
        odw = False
# base rate: every 21st day with a full 24-month window
baza = [krach_w(i) for i in range(252, len(c) - H, 21)]
w = {"od": d[0].isoformat(), "epizody": [{"data": d[i].isoformat(), "krach_20_w_24_mies": krach_w(i)} for i in ep],
     "szansa_po_odwroceniu_proc": round(100 * sum(krach_w(i) for i in ep) / len(ep), 0) if ep else None,
     "szansa_bazowa_proc": round(100 * sum(baza) / len(baza), 1)}
w["przydatny"] = bool(ep) and w["szansa_po_odwroceniu_proc"] >= 2 * w["szansa_bazowa_proc"]
json.dump(w, open(os.path.join(HERE, "k7_wynik.json"), "w"), indent=1); print(json.dumps(w))


# Post-hoc check (noted in WYNIKI): the rule's base rate counts days already deep in a bear market.
# Stricter reading: a NEW fall of >=20% from the highest price reached after the signal day.
def nowy_krach(i):
    sz = c[i]
    for j in range(i, min(i + H, len(c))):
        sz = max(sz, c[j])
        if c[j] <= 0.8 * sz:
            return True
    return False


baza2 = [nowy_krach(i) for i in range(252, len(c) - H, 21)]
w["scisle"] = {"szansa_po_odwroceniu_proc": round(100 * sum(nowy_krach(i) for i in ep) / len(ep), 0), "szansa_bazowa_proc": round(100 * sum(baza2) / len(baza2), 1),
               "epizody": [nowy_krach(i) for i in ep]}
json.dump(w, open(os.path.join(HERE, "k7_wynik.json"), "w"), indent=1); print(json.dumps(w["scisle"]))
