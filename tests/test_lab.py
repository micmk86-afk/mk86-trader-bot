"""Tests for the paper trading laboratory (no network)."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lab

t0 = int(dt.datetime(2027, 1, 4, tzinfo=lab.UTC).timestamp())
def bary(ceny, krok=3600):
    return [(t0 + krok * i, c, c * 1.002, c * 0.998, c) for i, c in enumerate(ceny)]
# a dip and a rally: the stop and target logic gives closed trades with sensible fields
ceny = [100 + (i % 24 - 12) * 0.1 for i in range(200)] + [100 + 0.3 * i for i in range(100)]
g = bary(ceny); d = bary([100 + 0.5 * i for i in range(120)], 86400)
rek = lab.symuluj({"BTC-USD": ("krypto", g, d)}, dt.datetime(2027, 1, 4, tzinfo=lab.UTC), dt.datetime(2027, 3, 1, tzinfo=lab.UTC))
assert rek and {r["typ"] for r in rek} <= {"kupno", "CFD", "opcja"}
assert all(r["waluta"] == "USD" for r in rek)
assert not any(r["typ"] == "kupno" and r["kierunek"] == "spadek" for r in rek)   # buying outright is long only
assert all(isinstance(r["strata_w_zysk"], bool) for r in rek)
# options: a call gains when the price rises, a put when it falls
assert lab.bs(110, 100, 0.02, 0.3, True) > lab.bs(100, 100, 0.02, 0.3, True) > 0
assert lab.bs(90, 100, 0.02, 0.3, False) > lab.bs(100, 100, 0.02, 0.3, False) > 0
# long positions: up and down CFDs mirror each other, nothing converted between currencies
dl = lab.dlugie({"PKO.WA": ("GPW", bary([50, 51, 52]), [])}, dt.datetime(2027, 1, 10, tzinfo=lab.UTC))
assert {x["waluta"] for x in dl} == {"PLN"} and len(dl) == 3
w, _ = lab.ocena_pomyslow(rek)
assert set(w.values()) <= {"pomógł", "zaszkodził", "bez znaczenia"}
assert "Transakcji zamkniętych" in lab.raport(rek, dl, "test")
# additions: market state, random twin, loss causes, IKE paper before the start
tss, stany = lab.stany_rynku(bary([100 + 0.5 * i for i in range(120)], 86400))
assert stany[-1] == "trend wzrostowy" and len(tss) == 120
assert all(r["stan_rynku"] for r in rek) and all((r["przyczyna_straty"] is None) == (r["wynik_proc"] > 0) for r in rek)
lw = lab.losowanie([dict(pomysl="X", typ="CFD", wynik_proc=1.0 + 0.01 * i, losowy_proc=0.0) for i in range(10)])
assert lw["X | CFD"]["bije_losowanie"] and lab.tydzien_wynikow([1000.0], 1000.0 + 86400)
assert "Start 11.01.2027" in lab.ike_papier(dt.datetime(2027, 1, 1, tzinfo=lab.UTC))
print("test_lab: OK")
