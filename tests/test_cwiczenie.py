"""Offline test of the chart exercise."""
import datetime as dt, math, os, random, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cwiczenie
cwiczenie.STAN = os.path.join(tempfile.mkdtemp(), "c.json")
cwiczenie.HERE = os.path.dirname(cwiczenie.STAN); os.makedirs(os.path.join(cwiczenie.HERE, "status"), exist_ok=True)
ser = [(dt.date(2020, 1, 1) + dt.timedelta(days=i), 100 + 10 * math.sin(i / 9) + i * 0.05) for i in range(400)]
plik = cwiczenie.nowe(random.Random(1), pobierz=lambda s: ser)
assert os.path.exists(plik)
t = cwiczenie.odpowiedz(True)
assert "z 1" in t and "zawsze w górę" in t
assert "Najpierw" in cwiczenie.odpowiedz(False)
print("test_cwiczenie: OK")
