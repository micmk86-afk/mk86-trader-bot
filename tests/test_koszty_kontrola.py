"""Shared cost model and price-data check (31.12.2026)."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dane_kontrola, koszty, komendy, portfel, lab

assert abs(koszty.RUNDA_CFD_USD - 0.0173) < 1e-12 and abs(koszty.STRONA_AKCJE_USD - 0.006) < 1e-12
assert koszty.strona("PLN", "etf") == koszty.SPREAD_ETF and koszty.runda("EUR", "etf") == 2 * (0.0005 + 0.005)
# live modules take their costs from koszty.py
assert komendy.KOSZT_TR == koszty.RUNDA_CFD_USD and portfel.KOSZT == koszty.STRONA_AKCJE_USD and lab.KOSZT_WALUTY == koszty.PRZEWALUTOWANIE

d0 = dt.date(2026, 12, 1)
dni = [d0 + dt.timedelta(days=k) for k in range(20)]
ok = [100 + k * 0.5 for k in range(20)]
assert dane_kontrola.sprawdz(dni, ok, "etf", dzis=dt.date(2026, 12, 22)) == []
zle = ok[:10] + [c * 4.34 for c in ok[10:]]                     # the ETFSP500.WA case: +334% in one day
p = dane_kontrola.sprawdz(dni, zle, "etf", dzis=dt.date(2026, 12, 22))
assert p and p[0].startswith("skok ceny +33"), p
assert dane_kontrola.sprawdz(dni, zle, "akcje", dzis=dt.date(2026, 12, 22))   # even for a stock 334% is too much
assert dane_kontrola.sprawdz(dni, ok, "etf", dzis=dt.date(2027, 1, 30)) == ["ostatnia cena sprzed 41 dni"]
assert "brak cen przez 15 dni" in dane_kontrola.sprawdz([d0, d0 + dt.timedelta(days=15)], [1, 1], "etf", dzis=d0 + dt.timedelta(days=16))
assert dane_kontrola.sprawdz(dni, [None] + ok[1:-1] + [0], "etf", dzis=dt.date(2026, 12, 22))[0] == "cena zero lub ujemna"
assert "daty nie rosną" in dane_kontrola.sprawdz(list(reversed(dni)), ok, "etf", dzis=dt.date(2026, 12, 22))
print("test_koszty_kontrola: OK")
