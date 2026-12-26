"""Known-answer tests for metody.py and the YouTube backtester (a tester must give the right answer on data where it is known)."""
import datetime as dt, importlib.util, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import metody as M
ceny = [100 * 1.001 ** i for i in range(1000)]          # steady +0.1% a bar
b = M.losowy_blizniak([10] * 5, ceny)
assert abs(b - (1.001 ** 50 - 1)) < 1e-9                 # any 5 holds of 10 bars earn exactly this
assert M.sasiedzi({1: 1.0, 2: 1.2, 3: 0.9}, 2) and not M.sasiedzi({1: 0.1, 2: 1.2, 3: 0.9}, 2)
assert abs(M.dwumian(20, 30) - 0.04937) < 1e-4 and M.bonferroni(0.05, 6) < 0.0084
s = importlib.util.spec_from_file_location("yt", os.path.join(ROOT, "youtube", "test.py")); yt = importlib.util.module_from_spec(s); s.loader.exec_module(yt)
rows = [(dt.date(2020, 1, 1) + dt.timedelta(days=i), 100 + i, 101 + i, 99 + i, 100 + i) for i in range(50)]
tr = yt.symuluj(rows, lambda i: i == 10, lambda i, w: i == 20, 0.0)
assert tr == [(11, 21, rows[21][1] / rows[11][1] - 1)]   # signal on close 10 -> buy open 11, signal 20 -> sell open 21
print("test_metody: OK")
