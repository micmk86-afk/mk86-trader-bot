"""Offline tests for wykresy.py (synthetic prices)."""
import datetime as dt, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import odczyt_wykresow as wykresy

d0 = dt.date(2015, 1, 1)
ser = [(d0 + dt.timedelta(days=i), 100 * math.exp(0.0003 * i + 0.05 * math.sin(i / 40))) for i in range(2500)]
w = wykresy.odczyt({"^GSPC": ser})
assert len(w) == 1 and 0 <= w[0]["p_zawsze"] <= 1 and w[0]["n_podobne"] > 0
txt = wykresy.tekst(w)
assert "S&amp;P" in txt or "S&P" in txt and "porada" in txt
log = [{"sym": "^GSPC", "data": "2018-01-01", "cena": 1.0, "p_podobne": 0.7, "p_zawsze": 0.6}]
oc = wykresy.ocena(log, {"^GSPC": ser})
assert oc and oc["ocenionych"] == 1 and oc["wyzej_po_roku"] == 1.0 and oc["brier_wykres"] < oc["brier_baza"]
print("test_odczyt_wykresow: OK")
