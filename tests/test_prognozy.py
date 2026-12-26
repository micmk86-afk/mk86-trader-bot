"""Offline test of prognozy/model.py features and model on synthetic prices."""
import datetime as dt, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "prognozy"))
import model as M
d0 = dt.date(2015, 1, 1)
ser = [(d0 + dt.timedelta(days=i), 100 * math.exp(0.0003 * i + 0.03 * math.sin(i / 17))) for i in range(1200)]
d, X, c, _ = M.cechy(ser)
assert len(d) == len(X) == len(c) and X.shape[1] == 13
y = (c[5:] > c[:-5]).astype(int)
p = M.model().fit(X[:-5], y).predict_proba(X[-1:])[0, 1]
assert 0 <= p <= 1
print("test_prognozy: OK")
