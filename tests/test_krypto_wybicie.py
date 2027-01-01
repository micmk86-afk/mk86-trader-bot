"""krypto_wybicie.py on synthetic prices: next-close execution, exit, idempotence, brake R6."""
import datetime as dt, os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import krypto_wybicie as kw

d0 = dt.date(2026, 1, 1)
ser = [(d0 + dt.timedelta(days=k), 100.0 + (k % 3) * 0.1) for k in range(30)]
s = kw.nowy_stan(d0)
ser.append((d0 + dt.timedelta(days=30), 110.0))                      # breakout close
assert kw.krok(s, {"X-USD": ser}, dt.date(2026, 2, 1)) == [] and s["czeka"] == {"X-USD": "kup"}
assert kw.krok(s, {"X-USD": ser}, dt.date(2026, 2, 1)) == []          # same day twice: nothing
ser.append((d0 + dt.timedelta(days=31), 111.0))
L = kw.krok(s, {"X-USD": ser}, dt.date(2026, 2, 2))
assert "Kup X po 111" in L[0] and s["otwarte"]["X-USD"]["wejscie"] == 111.0
ser.append((d0 + dt.timedelta(days=32), 90.0))                        # below the 10-day low
kw.krok(s, {"X-USD": ser}, dt.date(2026, 2, 3)); assert s["czeka"] == {"X-USD": "sprzedaj"}
ser.append((d0 + dt.timedelta(days=33), 88.8))
L = kw.krok(s, {"X-USD": ser}, dt.date(2026, 2, 4))
assert "Sprzedaj X" in L[0] and abs(s["zamkniete"][0]["netto"] - (0.995 ** 2 * 88.8 / 111 - 1)) < 1e-12
random.seed(1)
zle = [{"netto": random.gauss(-0.03, 0.05)} for _ in range(150)]
assert kw.hamulec(zle)[0] and not kw.hamulec(zle[:50])[0]
assert not kw.hamulec([{"netto": random.gauss(0.03, 0.05)} for _ in range(150)])[0]
s2 = kw.nowy_stan(d0); s2["zamkniete"] = zle
L = kw.krok(s2, {"X-USD": ser}, dt.date(2026, 3, 1))
assert s2["wylaczony"] and "Hamulec" in L[-1] and kw.krok(s2, {"X-USD": ser}, dt.date(2026, 3, 2)) == []
print("test_krypto_wybicie: OK")
