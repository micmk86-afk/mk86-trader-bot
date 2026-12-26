import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import szkola
assert len(szkola.LEKCJE) >= 30
dni = {szkola.lekcja(dt.date(2027, 1, 1) + dt.timedelta(days=k)) for k in range(len(szkola.LEKCJE))}
assert len(dni) == len(szkola.LEKCJE)            # every lesson appears once per cycle
assert "1/" in szkola.lekcja(nr=1) and "/szkola" in szkola.krotko(dt.date(2027, 1, 1))
assert all(len(t) < 40 and opis and prz for t, opis, prz in szkola.LEKCJE)
print("test_szkola: OK")
