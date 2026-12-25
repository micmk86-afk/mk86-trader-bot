import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import obserwacje as O, prognozy as P
ceny = {"A": {"2027-01-01": 100, "2027-03-01": 110, "2027-06-01": 120}, "B": {"2027-01-01": 50, "2027-06-01": 51}}
get = lambda s, od, do: {k: v for k, v in ceny[s].items()}
assert abs(O.zwrot(["A"], "2027-01-04", "2027-06-01", get) - 0.2) < 1e-9
o = {"nazwa": "x", "sym": ["A"], "od": "2027-01-04", "do": "2027-06-01", "wzgl": ["B"]}
assert O.stan(o, "2026-12-25", get).startswith("startuje 2027-01-04 (za 10 dni)")
s = O.stan(o, "2027-03-02", get); assert s.startswith("w trakcie: +10,0%") and "różnica" in s, s
assert O.stan(o, "2027-07-01", get).startswith("zakończona: +20,0%")
assert O.stan(o, "2027-03-02", lambda *a: (_ for _ in ()).throw(OSError())) == "brak danych"
dane = [{"co": "A rośnie", "typ": "wzrost", "sym": ["A"], "od": "2027-01-04", "do": "2027-06-01", "szansa": 0.8},
        {"co": "B lepsze od A", "typ": "lepszy", "sym": ["B"], "wzgl": ["A"], "od": "2027-01-04", "do": "2027-06-01", "szansa": 0.7},
        {"co": "ręczna", "typ": "reczna", "do": "2027-12-31", "szansa": 0.9}]
t = P.tekst("2027-07-01", get, dane)
assert "3 zapisanych, 2 rozliczonych" in t and "Trafione 1 z 2" in t and "Briera 0.26" in t and "ręczna" in t, t
assert "0 rozliczonych" in P.tekst("2026-12-25", get, dane)
assert len(P.wczytaj()) >= 5
print("test_obserwacje: OK")
