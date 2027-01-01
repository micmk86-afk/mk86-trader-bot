"""rok2027.py (no network)."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rok2027 as R

pl = {"X": ("x", 1, 3)}                       # worst Jan, best Mar
st = R.nowy()
R.krok(st, dt.date(2027, 2, 1), {"X": 10.0, "SPY": 100.0}, pl)     # after Jan -> buy
assert "X|kup" in st["otwarte"]
assert R.krok(st, dt.date(2027, 2, 20), {"X": 10.0, "SPY": 100.0}, pl) == []
R.krok(st, dt.date(2027, 3, 1), {"X": 10.5, "SPY": 101.0}, pl)
R.krok(st, dt.date(2027, 4, 1), {"X": 11.0, "SPY": 102.0}, pl)     # after Mar -> sell long, open short
t = st["zamkniete"][0]
assert t["kierunek"] == "kup" and abs(t["netto"] - 1000 * (0.994 ** 2 * 1.1 - 1)) < 0.01 and "X|sprzedaj" in st["otwarte"]
R.krok(st, dt.date(2028, 1, 1), {"X": 9.9, "SPY": 103.0}, pl)       # year end closes all
s = [x for x in st["zamkniete"] if x["kierunek"] == "sprzedaj"][0]
assert abs(s["netto"] - 1000 * (0.994 ** 2 * (2 - 0.9) - 1)) < 0.01 and not st["otwarte"]
assert "KUP" in R.tekst(st)
assert len(R.plan()) > 30
print("test_rok2027: OK")
