import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import krypto24 as k
led = {"doby": {}}; d = k.START
while d <= k.KONIEC_TESTU:
    led["doby"][d.isoformat()] = {"transakcje": [{"wynik_proc": 0.5 + 0.1 * (i % 3)} for i in range(10)]}; d += dt.timedelta(days=1)
assert "stan po" in k.stan_testu(led, "2027-02-25") and k.stan_testu(led, "2027-02-10") == ""
assert "ZALICZONY" in k.stan_testu(led, "2027-03-25") and "NIEZALICZONY" not in k.stan_testu(led, "2027-03-25")
print("test_krypto24_werdykt: OK")
