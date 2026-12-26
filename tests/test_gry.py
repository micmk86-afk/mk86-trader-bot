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
