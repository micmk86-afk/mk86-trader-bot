import datetime as dt, os, sys, tempfile, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import raport_tygodniowy as R
d = {str(dt.date(2026, 12, 1) + dt.timedelta(days=i)): 100 + i for i in range(20)}
z = R.zmiana("X", get=lambda s: d)
assert abs(z - (119 / 112 - 1) * 100) < 1e-9, z
assert R.zmiana("X", get=lambda s: {}) is None
t = R.tekst(zm={"VWCE.DE": 1.26, "AAPL": -2.0, "NVDA": 3.0}, sec={"AAPL": ["8-K"]}, nas=(0.3, 5), yt="", obs="", prog="")
assert "VWCE (akcje świata): +1,3%" in t and "NVDA +3,0%, AAPL −2,0%" not in t and "AAPL – ważne zdarzenie" in t and "raczej dobry" in t, t
assert "Obligacje PL: brak danych" in t
with tempfile.TemporaryDirectory() as k:
    json.dump({str(dt.date.today()): {"nastroj": 0.5}}, open(os.path.join(k, "a.json"), "w"))
    m, n = R.nastroj(katalog=k); assert n == 1 and m == 0.5
print("test_raport_tygodniowy: OK")
