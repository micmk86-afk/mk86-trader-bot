"""Tests for the 24/7 crypto paper trader."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import krypto24 as K

dzien = dt.date(2027, 1, 5)
s0 = int(dt.datetime.combine(dzien, dt.time(), K.UTC).timestamp())
def bary(ceny, od=-30):
    return [(s0 + 300 * (od + i), c, c * 1.001, c * 0.999, c, 10.0) for i, c in enumerate(ceny)]

# warm-up falling, then a steady rise after 00:30: one long closed by the target
ceny = [100 - 0.05 * i for i in range(60)] + [97 + 0.1 * i for i in range(100)]
tr, otw = K.doba({"BTC": bary(ceny)}, dzien)
assert tr and tr[0]["kierunek"] == "kup" and tr[0]["powod"] == "cel" and tr[0]["wynik_proc"] > 1.3, tr
assert all("00:30" <= x["wejscie_czas"] for x in tr)
# mirror: a short with a profit
ceny2 = [100 + 0.05 * i for i in range(60)] + [103 - 0.1 * i for i in range(100)]
tr2, _ = K.doba({"ETH": bary(ceny2)}, dzien)
assert tr2 and tr2[0]["kierunek"] == "short" and tr2[0]["wynik_proc"] > 1.3, tr2
# a whole day: never more than 20 entries, nothing left open at 23:55
import random
random.seed(2)
wiele = {s: bary([100 + random.gauss(0, 0.5) * ((i % 9) - 4) for i in range(30 + 288)]) for s in K.MONETY}
tr3, otw3 = K.doba(wiele, dzien)
assert len(tr3) <= 20 and not otw3
assert "bez transakcji" in K.tekst("2027-01-05", [], 0, 0)
print("test_krypto24: OK")
