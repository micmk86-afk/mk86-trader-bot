"""Paper portfolio: buy, sell, costs and the S&P comparison, on fake prices (no network)."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import portfel

portfel.PLIK = os.path.join(tempfile.mkdtemp(), "p.json")
ceny = {"NVDA": (100.0, "USD"), "SPY": (500.0, "USD"), "USDPLN=X": (4.0, "PLN")}
f = lambda s: ceny[s]
t = portfel.kup(["NVDA", "1000"], f)
assert "Kupione" in t, t
s = portfel.wczytaj()
assert abs(s["gotowka"] - 9000) < 1e-6
assert abs(s["pozycje"]["NVDA"]["szt"] - 1000 * 0.994 / 400) < 1e-9
assert "Masz na niby" in portfel.kup(["NVDA", "99999"], f)
ceny["NVDA"] = (110.0, "USD")
t = portfel.portfolio(f)
assert "NVDA" in t and "S&P 500" in t, t
t = portfel.sprzedaj(["NVDA"], f)
wynik = 1000 * 0.994 / 400 * 110 * 4 * 0.994 - 1000
assert "Sprzedane" in t and abs(portfel.wczytaj()["historia"][-1]["wynik"] - round(wynik, 2)) < 0.01, t
assert "Nie masz" in portfel.sprzedaj(["NVDA"], f)
assert "Nie znalazłem" in portfel.kup(["XXXX", "10"], lambda s: (_ for _ in ()).throw(KeyError(s)))
print("ok")
