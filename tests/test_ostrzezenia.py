"""ostrzezenia.py and the /kup guard (no network)."""
import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ostrzezenia, portfel

stara = [100 + 0.01 * k for k in range(600)]
assert ostrzezenia.flagi(stara) == []
deb = [10 - 0.05 * k for k in range(100)]                        # IPO, falling first month
f = ostrzezenia.flagi(deb)
assert any("debiut" in x for x in f) and any("pierwszy miesiąc" in x for x in f), f
assert any("5 USD" in x for x in ostrzezenia.flagi([4.0] * 300))
assert not any("5 USD" in x for x in ostrzezenia.flagi([4.0] * 300, "PLN"))
assert any("Wzrost" in x for x in ostrzezenia.flagi([10 + 0.2 * k for k in range(300)]))
assert any("70%" in x for x in ostrzezenia.flagi([100.0] * 299 + [20.0]))

portfel.PLIK = os.path.join(tempfile.mkdtemp(), "p.json")
cena = lambda s: (10.0, "USD") if s != "PLN=X" else (1.0, "PLN")
r = portfel.kup(["NEW", "500"], pobierz=cena, hist=lambda s: (deb, "USD"))
assert r.startswith("🛑") and "/kup NEW 500 !" in r
r2 = portfel.kup(["NEW", "500", "!"], pobierz=cena, hist=lambda s: (deb, "USD"))
assert not r2.startswith("🛑"), r2
r3 = portfel.kup(["OLD", "500"], pobierz=cena, hist=lambda s: (stara, "USD"))
assert not r3.startswith("🛑"), r3
print("test_ostrzezenia: OK")
