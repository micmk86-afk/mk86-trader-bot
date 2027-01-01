"""radar.py (no network)."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import radar as R

d0 = dt.date(2026, 1, 1)
spad = [100 - 0.5 * k for k in range(60)]
wzrost = spad + [spad[-1] + 3 * k for k in range(1, 40)]
# find the day the cross happens
for n in range(55, len(wzrost)):
    if R.sygnal(wzrost[:n]) == "kup":
        break
assert R.sygnal(wzrost[:n]) == "kup"
ser = lambda c: [(d0 + dt.timedelta(days=i), x) for i, x in enumerate(c)]
st = R.nowy()
L = R.krok(st, dt.date(2027, 1, 5), {"NVDA": ser(wzrost[:n]), "^GSPC": ser([100.0] * n)})
assert "NVDA" in st["otwarte"] and any("Kupno NVDA" in x for x in L)
assert R.krok(st, dt.date(2027, 1, 5), {}) == []
down = wzrost[:n] + [wzrost[n - 1] - 4 * k for k in range(1, 40)]
for m in range(n + 1, len(down)):
    if R.sygnal(down[:m]) == "sprzedaj":
        break
R.krok(st, dt.date(2027, 2, 5), {"NVDA": ser(down[:m]), "^GSPC": ser([100.0] * m)})
assert st["zamkniete"] and st["zamkniete"][0]["grupa"] == "AI" and "NVDA" not in st["otwarte"]
assert "AI na niby: 1 zamkniętych" in R.tekst(st)
assert abs(R.koszt("^GSPC") - 0.00865) < 1e-4 and R.koszt("PKO.WA") == 0.001 and R.koszt("NVDA") == 0.006
print("test_radar: OK")
