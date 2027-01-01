"""mniej_popularne/test.py on synthetic prices (no network)."""
import datetime as dt, importlib.util, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
spec = importlib.util.spec_from_file_location("mp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mniej_popularne", "test.py"))
mp = importlib.util.module_from_spec(spec); spec.loader.exec_module(mp)

d0 = dt.date(2015, 1, 1)
fala = [(d0 + dt.timedelta(days=k), 100 * (1.0003 ** k) * (1 + 0.2 * math.sin(k / 40))) for k in range(1500)]
for r in "TWO":
    tr = mp.transakcje(fala, r, 0.005)
    assert tr, r
    assert all(t["do"] > t["od"] for t in tr)
    for a, b in zip(tr, tr[1:]):
        assert b["od"] > a["do"], "overlapping trades"
# costs: a flat series loses exactly two costs per trade
plasko = [(d0 + dt.timedelta(days=k), 100.0 + (0.001 if k % 2 else 0)) for k in range(400)]
for t in mp.transakcje(plasko, "W", 0.01):
    assert -0.021 < t["netto"] < -0.019
s = mp.staty([{"od": d0, "do": d0, "netto": x, "dryf": 0.0} for x in (0.01, 0.02, 0.03, 0.02)])
assert s["n"] == 4 and s["zl"] == 80 and s["t"] > 2
ok = mp.holm({"a": 0.001, "b": 0.02, "c": 0.5})
assert ok == {"a": True, "b": True, "c": False}
print("test_mniej_popularne: OK")
