"""sezon_zywnosc.py paper step (no network)."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import sezon_zywnosc as Z

tab = Z.tabela()
best = {s: Z.najlepsze(tab, s) for s in Z.ETF}
m = best["DBA"][0]
stan = Z.nowy_stan(dt.date(2027, m, 1))
ceny = {s: 10.0 for s in Z.ETF}
L = Z.krok(stan, dt.date(2027, m, 1), ceny, tab)
assert "DBA" in stan["otwarte"] and any("DBA" in x for x in L)
assert Z.krok(stan, dt.date(2027, m, 15), ceny, tab) == []          # idempotent per month
nxt = m % 12 + 1
ceny2 = {s: 11.0 for s in Z.ETF}
Z.krok(stan, dt.date(2027 + (m == 12), nxt, 1), ceny2, tab)
t = [x for x in stan["zamkniete"] if x["etf"] == "DBA"][0]
assert abs(t["netto"] - (1000 * 0.994 ** 2 * 1.1 - 1000)) < 0.01
r, tr = Z.kalendarz(tab, 8)
assert any("świnie" in o for _, o in tr)
assert "49%" in Z.tekst(dt.date(2027, 8, 1), ceny_fn=lambda s: 10.0)
print("test_sezon_zywnosc: OK")
