"""moc.py (verdict 'nie wiem'), sejf.py (vault), monthly base-rate forecasts."""
import datetime as dt, json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import moc, sejf, prognozy

assert moc.werdykt(239, 0.02, 0.04)[0] == "przewaga"
assert moc.werdykt(5000, -0.017, 0.004)[0] == "brak"
k, o = moc.z_t(19, 0.0833, 2.24)                       # SPY 1 rok from horyzonty
assert k == "nierozstrzygniete" and "53 okien" in o, o
assert moc.werdykt(2, 0.1, 0.1)[0] == "nierozstrzygniete"
assert moc.z_wynikow([0.001, -0.001] * 2000)[0] == "brak"   # many windows, tiny sd: sensitive test, nothing found

d = [dt.date(2023, 12, 29), dt.date(2024, 1, 2), dt.date(2024, 6, 3)]
assert sejf.przytnij(d, [1, 2, 3]) == ([d[0]], [1])
tmp = tempfile.mkdtemp(); log = os.path.join(tmp, "s.json")
try:
    sejf.otworz("x", "nie_ma.md", d, [1, 2, 3], plik=log); assert False
except ValueError:
    pass
assert sejf.otworz("x", "SEJF.md", d, [1, 2, 3], plik=log) == (d[1:], [2, 3])
try:
    sejf.otworz("x", "SEJF.md", d, [1, 2, 3], plik=log); assert False
except PermissionError:
    pass
assert len(sejf.otwarcia(log)) == 1

pl = os.path.join(tmp, "p.json"); json.dump([], open(pl, "w"))
assert prognozy.dodaj_miesieczne(dt.date(2027, 2, 14), pl) == 4
assert prognozy.dodaj_miesieczne(dt.date(2027, 2, 20), pl) == 0      # once a month
P = json.load(open(pl))
assert P[0]["od"] == "2027-02-01" and P[0]["do"] == "2027-02-28" and 0.5 < P[0]["szansa"] < 0.8
assert "4 zapisanych" in prognozy.tekst("2027-02-15", dane=P)
print("test_moc_sejf: OK")
