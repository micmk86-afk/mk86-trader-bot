import datetime as dt, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dyscyplina as d
d.PLIK = os.path.join(tempfile.mkdtemp(), "d.json"); d._cena_sygnalu = lambda *a: None
t = dt.datetime(2026, 12, 28, 15)
assert "🧊" not in d.transakcja(["AAPL", "-0.5", "kliknąłem"], t)
assert "🧊" not in d.transakcja(["AAPL", "1", "kliknąłem"], t)
d.transakcja(["MSFT", "-0.3", "kliknąłem"], t); d.transakcja(["MSFT", "-0.2", "kliknąłem"], t)
assert "🧊" in d.transakcja(["NVDA", "-0.1", "kliknąłem"], t)
print("test_przerwa_3_straty: OK")
