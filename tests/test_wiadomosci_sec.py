"""wiadomosci.py event categories (no network)."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wiadomosci as W

d = dt.date
lista = [(d(2025, 3, 1), "424B5", ""), (d(2025, 4, 1), "8-K", "3.01,9.01"), (d(2025, 5, 1), "NT 10-K", ""),
         (d(2025, 6, 1), "8-K", "1.03"), (d(2025, 7, 1), "10-Q", ""), (d(2024, 1, 1), "S-1", "")]
z = W.zdarzenia(lista, d(2025, 1, 1), d(2025, 12, 31))
assert [len(z[k]) for k in "ROGU"] == [1, 1, 1, 1], z
assert W.zdarzenia(lista, d(2025, 8, 1), d(2025, 12, 31)) == {"R": [], "O": [], "G": [], "U": []}
assert "Zgłoszenia SEC tylko dla spółek z USA" in W.analiza("CDR.WA", z_naglowkami=False)
print("test_wiadomosci_sec: OK")
ev = {"splits": {"1": {"date": 1740580200, "numerator": 1.0, "denominator": 72.0}, "2": {"date": 1740580200, "numerator": 2.0, "denominator": 1.0}}}
assert W.scalenia(ev, d(2025, 1, 1), d(2025, 12, 31)) == [d(2025, 2, 26)]
assert W.scalenia(ev, d(2026, 1, 1), d(2026, 12, 31)) == []
print("test_wiadomosci_sec (scalenia): OK")
