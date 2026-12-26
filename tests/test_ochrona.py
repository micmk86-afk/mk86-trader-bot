import datetime as dt, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ochrona
ochrona.PLIK = os.path.join(tempfile.mkdtemp(), "pozycje.json")
assert "Brak" in ochrona.komenda_pozycja([])
assert "Obserwuję ANT" in ochrona.komenda_pozycja(["ant", "100"]) and ochrona.wczytaj()["pozycje"]["ANT"]["zero"] == 100
def fake(cena, wczoraj):
    return lambda sym, r, i: {"meta": {"regularMarketPrice": cena}, "indicators": {"quote": [{"close": [wczoraj, cena]}]}}
d = dt.date(2027, 1, 5)
assert ochrona.sprawdz_pozycje(d, fake(150, 152)) == []                       # nothing to say
w = ochrona.sprawdz_pozycje(d, fake(102, 120)); assert len(w) == 2            # near zero + 12% drop
assert ochrona.sprawdz_pozycje(d, fake(101, 120)) == []                       # once per day
assert len(ochrona.sprawdz_pozycje(d + dt.timedelta(days=1), fake(101, 102))) == 1
lock = ochrona.sprawdz_pozycje(dt.date(2027, 2, 10), fake(150, 150)); assert any("90 dni" in x and "za tydzień" in x for x in lock)
assert any("180 dni" in x and "dziś" in x for x in ochrona.sprawdz_pozycje(dt.date(2027, 5, 18), fake(150, 150)))
assert "Nie obserwuję" in ochrona.komenda_pozycja(["ANT", "usun"])
# risk card on synthetic data
ts = list(range(1700000000, 1700000000 + 300 * 86400, 86400))
def fk(sym, r, i):
    c = [100 * (1.001 ** k) * (1.05 if k % 10 == 0 else 1) for k in range(300)] if sym != "SPY" else [100 + k * 0.05 for k in range(300)]
    return {"meta": {"currency": "USD"}, "timestamp": ts, "indicators": {"adjclose": [{"adjclose": c}], "quote": [{"close": c}]}}
k = ochrona.karta("xyz", fk); assert "Karta ryzyka: XYZ" in k and "przewalutowanie" in k and "S&P 500" in k
print("test_ochrona: OK")
