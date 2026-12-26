import datetime as dt, os, random, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import gry
gry.STAN = os.path.join(tempfile.mkdtemp(), "gry.json")
# known answers for the exit plans: steady +1% a session hits the +10% target first for plan B
c = [100 * 1.01 ** k for k in range(30)]
assert abs(gry.wynik_planu(c, 0, 0.05, 0.10) - (0.10 - gry.KOSZT)) < 1e-9
assert abs(gry.wynik_planu(c, 0, None, None) - (c[20] / 100 - 1 - gry.KOSZT)) < 1e-9
d = [100 * 0.99 ** k for k in range(30)]
assert gry.wynik_planu(d, 0, 0.05, 0.10) < -0.05 - gry.KOSZT + 1e-9       # stop hit (close past it)
# quiz round trip
q = gry.quiz(random.Random(3)); assert "/a" in q and "/d" in q
dobra = gry.wczytaj()["pytanie"]["dobra"]
assert "✅" in gry.odpowiedz(gry.LITERY[dobra]) and gry.wczytaj()["quiz"]["trafne"] == 1
# plan round trip with fake prices
fake = [(dt.date(2000, 1, 1) + dt.timedelta(days=k), 100 + 10 * ((k // 7) % 3)) for k in range(400)]
plik, podpis = gry.plan(random.Random(1), pobierz=lambda s: fake)
assert os.path.exists(plik) and "/c" in podpis
r = gry.odpowiedz("a"); assert "Najlepszy" in r and gry.wczytaj()["plan"]["wszystkie"] == 1
assert "Najpierw" in gry.odpowiedz("b")
print("test_gry: OK")

# live game: fake 15-min bars, guess "higher", settle with a later bar
t0 = 1798300000
bary = [(t0 + 900 * k, 100, 101, 99, 100 + k * 0.1) for k in range(80)]
plik, podpis = gry.live(teraz=t0 + 900 * 80, rnd=random.Random(2), pobierz=lambda s, r, i: bary)
assert os.path.exists(plik) and "/wyzej" in podpis; os.remove(plik)
cena0 = gry.wczytaj()["live_pytanie"]["cena"]
assert "Zapisane" in gry.typ_live(True, teraz=t0 + 900 * 80)
assert gry.rozlicz_live(teraz=t0 + 900 * 80 + 60) == []                       # hour not over yet
pozniej = [(t0 + 900 * 80 + 300 * k, cena0 + 1, cena0 + 1, cena0 + 1, cena0 + 1) for k in range(30)]
w = gry.rozlicz_live(teraz=t0 + 900 * 80 + 3600 + 600, pobierz=lambda s, r, i: pozniej)
assert len(w) == 1 and "Trafione" in w[0] and gry.wczytaj()["live"]["trafne"] == 1
assert "Najpierw /live" in gry.typ_live(False)
assert gry.sesja_usa(1798300000) in (True, False)
print("test_gry live: OK")
assert "/live" in gry.podsumowanie() and "/quiz" in gry.podsumowanie()
gry.STAN = os.path.join(tempfile.mkdtemp(), "pusty.json")
import cwiczenie; cwiczenie.STAN = os.path.join(tempfile.mkdtemp(), "c.json")
assert gry.podsumowanie() == ""
print("test_gry podsumowanie: OK")
