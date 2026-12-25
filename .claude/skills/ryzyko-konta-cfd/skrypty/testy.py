"""Checks of the risk skill: ocena.py agrees with konto10.py, Sell positions mirror Buy, a bigger buffer lowers risk."""
import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(os.path.dirname(H), "dane")
poz = {"gold": 5000, "silver": 3000, "btc": 1000, "gbpjpy": 5000}
run = lambda *a, cwd=None: json.loads(subprocess.run([sys.executable, "-I", *a], capture_output=True, text=True, check=True, cwd=cwd).stdout)
tmp = tempfile.mkdtemp(); json.dump(poz, open(os.path.join(tmp, "pozycje.json"), "w"))
k = run(os.path.join(H, "konto10.py"), os.path.join(D, "weekly.csv"), "800", cwd=tmp)["konto_4tyg"]
o = run(os.path.join(H, "ocena.py"), json.dumps(poz), "800")
assert abs(k["10_lat"]["P(bufor wyczerpany)_%"] - o["P_wyczerpania_4tyg_%"]["10_lat_kontrola_tygodniowa"]) < 0.2, (k, o)
assert abs(k["ostatni_rok"]["P(bufor wyczerpany)_%"] - o["P_wyczerpania_4tyg_%"]["rok_kontrola_tygodniowa"]) < 0.2
wiekszy = run(os.path.join(H, "ocena.py"), json.dumps(poz), "3000")
assert wiekszy["P_wyczerpania_4tyg_%"]["rok_kontrola_codzienna"] <= o["P_wyczerpania_4tyg_%"]["rok_kontrola_codzienna"]
krotka = run(os.path.join(H, "ocena.py"), json.dumps({"gold": -5000}), "800")
assert krotka["ekspozycja_PLN"] == 5000 and krotka["udzial_w_ryzyku_%"]["gold"] == 100.0
d = o["P_wyczerpania_dluzej_%"]
assert d["13_tyg"]["bez_trendu"] <= d["26_tyg"]["bez_trendu"] <= d["52_tyg"]["bez_trendu"], d   # longer = riskier
r = run(os.path.join(H, "sciezka_roczna.py"), os.path.join(D, "weekly.csv"), "800", json.dumps(poz))
assert r["dryf 0"]["13_tyg"]["P(bufor wyczerpany)_%"] <= r["dryf 0"]["52_tyg"]["P(bufor wyczerpany)_%"], r
print("testy skilla ryzyko-konta-cfd: OK")
