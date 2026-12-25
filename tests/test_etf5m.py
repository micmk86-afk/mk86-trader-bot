"""Tests for the 5-minute ETF paper trader."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import etf5m

d0 = dt.datetime(2027, 1, 5, 9, 30, tzinfo=etf5m.NY)
def bary(ceny):
    return [(int((d0 + dt.timedelta(minutes=5 * i)).timestamp()), c, c * 1.0005, c * 0.9995, c, 1000.0) for i, c in enumerate(ceny)]

# falling then strongly rising: one long entry after 10:00, closed by the target
ceny = [100 - 0.05 * i for i in range(30)] + [98.5 + 0.08 * i for i in range(48)]
tr, otw = etf5m.dzien({"SPY": bary(ceny)})
assert tr and tr[0]["kierunek"] == "kup" and tr[0]["powod"] == "cel" and tr[0]["wynik_proc"] > 0.7, tr
assert all(x["wejscie_czas"] >= "10:00" for x in tr)
# a mirror: rising then falling gives a short with a profit
ceny2 = [100 + 0.05 * i for i in range(30)] + [101.5 - 0.08 * i for i in range(48)]
tr2, _ = etf5m.dzien({"QQQ": bary(ceny2)})
assert tr2 and tr2[0]["kierunek"] == "short" and tr2[0]["wynik_proc"] > 0.7, tr2
# never more than 20 entries in a day, nothing left open after 15:50
import random
random.seed(1)
wiele = {s: bary([100 + random.gauss(0, 0.3) * (i % 7) for i in range(78)]) for s in etf5m.ETFS}
tr3, otw3 = etf5m.dzien(wiele)
assert len(tr3) <= 20 and not otw3
assert "bez transakcji" in etf5m.podsumowanie_tekst("2027-01-05", [], {})
print("test_etf5m: OK")
# short session: open positions are closed at the last price for the day summary
_b = {"SPY": [(1798000000 + 300 * i, 100.0, 100.5, 99.5, 100.0 + 0.1 * i, 1000) for i in range(10)]}
_z = etf5m.zamknij_otwarte(_b, {"SPY": {"kier": 1, "wejscie": 100.0, "czas": "12:00"}})
assert len(_z) == 1 and _z[0]["powod"] == "koniec krótszej sesji" and _z[0]["wynik_proc"] > 0
print("test_etf5m (krótsza sesja): OK")
