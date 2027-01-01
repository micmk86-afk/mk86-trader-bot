"""Komendy Telegram i alarm: tylko własny czat, jedna odpowiedź na komendę, offset, stare wiadomości pomijane."""
import datetime as dt, json, os, sys, tempfile, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ["TELEGRAM_CHAT_ID"] = "-100123"; os.environ["TELEGRAM_BOT_TOKEN"] = "1:x"
import komendy
import prognozy; prognozy.PLIK = os.path.join(tempfile.mkdtemp(), "p.json")   # wieczor() adds monthly forecasts

done = []
komendy.odpowiedz = lambda c, a=(): done.append(c) or c in ("stan", "ike", "pomoc")
komendy.OFFSET = os.path.join(tempfile.mkdtemp(), "off.txt")
komendy.WIECZOR = os.path.join(tempfile.mkdtemp(), "w.txt")            # never touch the real status files
komendy.SKRZYNKA = os.path.join(tempfile.mkdtemp(), "do_wyslania.txt")
now = int(time.time())
msg = lambda uid, chat, text, age=0: {"update_id": uid, "message": {"chat": {"id": chat}, "text": text, "date": now - age}}
komendy.updates = lambda off: [msg(5, -100123, "/stan@MojBot"), msg(6, 999, "/ike"), msg(7, -100123, "/stan"),
                               msg(8, -100123, "/ike", age=8 * 3600), msg(9, -100123, "zwykła wiadomość"),
                               msg(10, -100123, "/pomoc")]
komendy.obsluz()
assert done == ["stan", "pomoc"], done                 # other chat ignored, duplicate once, stale skipped
assert open(komendy.OFFSET).read() == "11"
assert komendy.komenda("/Wynik@bot x") == "wynik" and komendy.komenda("tekst") is None

sent = []
komendy.notify.send = lambda t, html=False, **k: sent.append(t)
d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "data-5m")); os.makedirs(os.path.join(d, "paper"))
komendy.HERE = d
day = dt.date(2027, 1, 5)
assert komendy.alarm(day) is False                     # no session file: no alarm
open(os.path.join(d, "data-5m", "2027-01-05.csv.gz"), "w").close()
json.dump({"orb": {"done": {"AAPL": "2027-01-04"}}}, open(os.path.join(d, "paper", "ledger.json"), "w"))
assert komendy.alarm(day) is True and "nie działał" in sent[-1]
json.dump({"orb": {"done": {"AAPL": "2027-01-05"}}}, open(os.path.join(d, "paper", "ledger.json"), "w"))
assert komendy.alarm(day) is False
print("test_komendy: OK")

# data quality: a file where most stocks miss candles raises the alarm
import gzip
os.makedirs(os.path.join(d, "x"), exist_ok=True)
open(os.path.join(d, "tickers.txt"), "w").write("AAA\nBBB\n")
with gzip.open(os.path.join(d, "data-5m", "2027-01-06.csv.gz"), "wt") as f:
    f.write("symbol,czas_unix,open,high,low,close,volume\n")
    for i in range(78): f.write("AAA,%d,1,1,1,1,1\n" % i)
    for i in range(30): f.write("BBB,%d,1,1,1,1,1\n" % i)
assert komendy.jakosc(dt.date(2027, 1, 6)) is True and "niepełne" in sent[-1]
assert komendy.jakosc(dt.date(2027, 1, 7)) is None
n = len(sent); komendy.zapas(); assert len(sent) == n          # not set up: no message
print("test_komendy (jakość, zapas): OK")

assert komendy.przypomnienie(dt.date(2027, 1, 30)) is False
assert komendy.przypomnienie(dt.date(2027, 1, 31)) is True and "koniec stycznia" in sent[-1]
print("test_komendy (przypomnienie): OK")

# /podzial: bad input gets the help text, without downloading anything
import importlib.util
spec = importlib.util.spec_from_file_location("sym2", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ike_historia", "symulacja2.py"))
sym2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(sym2)
assert "Napisz udziały" in sym2.podzial_tekst(["50", "20"]) and "Napisz udziały" in sym2.podzial_tekst(["abc"])
assert komendy.komenda("/podzial 20 80") == "podzial"
print("test_komendy (podzial): OK")

# every new command answers, plain-language questions map to commands
import tempfile, dyscyplina, ike
komendy = importlib.reload(komendy)
dyscyplina.PLIK = os.path.join(tempfile.mkdtemp(), "d.json")
ike.PLIK = os.path.join(tempfile.mkdtemp(), "ike.json")
for cmd, args in (("przed", ()), ("dzwignia", ("10",)), ("transakcja", ("AAPL", "-1", "kliknąłem")), ("dyscyplina", ()),
                  ("seria", ()), ("emocje", ()), ("xtb", ()), ("status", ()), ("menu", ()), ("emerytura", ())):
    sent.clear()
    assert komendy.odpowiedz(cmd, args) and sent, cmd
assert komendy.z_pytania("Ile mam w IKE?") == "ike" and komendy.z_pytania("czy kliknąć ten sygnał") == "przed"
assert komendy.z_pytania("dzień dobry") is None
print("test_komendy (nowe komendy i pytania): OK")
import paper; paper.URLOP = os.path.join(tempfile.mkdtemp(), "u.json")
for cmd, args in (("slepe", ()), ("pomysl", ()), ("urlop", ("0",))):
    sent.clear(); assert komendy.odpowiedz(cmd, args) and sent, cmd
print("test_komendy (ślepe, pomysł, urlop): OK")
import prywatne
prywatne.KAT = tempfile.mkdtemp(); prywatne.META = os.path.join(prywatne.KAT, "meta.json")
out = []; komendy.notify.send = lambda t, html=False, **k: out.append(t)
assert komendy.odpowiedz("kopia", ()) and "nie ma czego" in out[-1], out
print("test_komendy (kopia): OK")
out = []; komendy.notify.send = lambda t, html=False, **k: out.append(t)
assert komendy.odpowiedz("koszty", ()) and "XTB" in out[-1], out
print("test_komendy (koszty): OK")
out = []; komendy.notify.send = lambda t, html=False, **k: out.append(t)
assert komendy.odpowiedz("pierwsza", ()) and "Pierwsza wpłata" in out[-1] and "/kupione" in out[-1], out
print("test_komendy (pierwsza): OK")
assert komendy.odpowiedz("test", ()) and "Test planu IKE" in out[-1] and "na minusie" in out[-1], out
print("test_komendy (test planu): OK")
assert komendy.odpowiedz("szansa", ()) and "Szansa na zysk" in out[-1] and "Sygnały ostrzegawcze" in out[-1], out
assert komendy.z_pytania("kiedy zysk na etf?") == "szansa"
assert komendy.odpowiedz("straty", ()) and "Nie sprzedawać w panice" in out[-1] and "32% okien" in out[-1], out[-1][:200]
assert komendy.z_pytania("jak ograniczyć straty?") == "straty"
assert komendy.z_pytania("kiedy zysk na etf?") == "szansa"
print("test_komendy (szansa, straty): OK")
import paper
paper.SPOKOJNIE = os.path.join(tempfile.mkdtemp(), "s.json")
assert paper.spokojnie() and paper.wyciszone()   # calm mode is on by default
out = []; komendy.notify.send = lambda t, html=False, **k: out.append(t)
for cmd, a in (("ikze", ()), ("poduszka", ("3000", "9000")), ("spokojnie", ())):
    assert komendy.odpowiedz(cmd, a) and out, cmd
assert not paper.spokojnie() and "wyłączony" in out[-1]
assert "3 mies." in out[-2] and "65" in out[-3]
print("test_komendy (ikze, poduszka, spokojnie): OK")
import datetime as _dt
from zoneinfo import ZoneInfo as _Z
komendy.WIECZOR = os.path.join(tempfile.mkdtemp(), "w.txt")
_stary_here = komendy.HERE; komendy.HERE = tempfile.mkdtemp()
out = []; komendy.notify.send = lambda t, html=False, **k: out.append(t)
assert not komendy.wieczor(_dt.datetime(2027, 1, 7, 18, 0, tzinfo=_Z("Europe/Warsaw")))   # before 20:00: nothing
_dzis = _dt.datetime.now(_dt.timezone.utc).replace(hour=12)
_f = lambda sym, rng="5d": {"timestamp": [int((_dzis - _dt.timedelta(days=41 - k)).timestamp()) for k in range(42)],
                            "indicators": {"quote": [{"close": [100.0 + (k % 3) for k in range(40)] + [100.0, 101.0]}]}}
komendy.KARTY = os.path.join(komendy.HERE, "karty.json"); komendy.P5 = os.path.join(komendy.HERE, "p5.json")
komendy.ike_niepotwierdzone = lambda d: ""
assert komendy.wieczor(_dt.datetime(2027, 1, 7, 20, 5, tzinfo=_Z("Europe/Warsaw")), _f) and "Dziś cisza" in out[-1] and "CZEKAJ" in out[-1] and "S&P 500 +1.0%" in out[-1], out[-1]
assert "piątkowe" in out[-1]   # 8.01.2027 is a Friday
assert not komendy.wieczor(_dt.datetime(2027, 1, 7, 21, 0, tzinfo=_Z("Europe/Warsaw")))   # once a day
os.makedirs(os.path.join(komendy.HERE, "status"))
open(os.path.join(komendy.HERE, "status", "wyslane-x.txt"), "w").write("2027-01-08")
open(os.path.join(komendy.HERE, "status", "wyslane-komendy.txt"), "w").write("2027-01-09")
out.clear(); assert komendy.wieczor(_dt.datetime(2027, 1, 9, 20, 5, tzinfo=_Z("Europe/Warsaw")), _f) and "Dziś cisza" in out[-1]   # only replies to commands
out.clear(); assert komendy.wieczor(_dt.datetime(2027, 1, 8, 20, 5, tzinfo=_Z("Europe/Warsaw")), _f) and "osobno" in out[-1]   # other messages went out: card still comes
komendy.SKRZYNKA = os.path.join(komendy.HERE, "status", "do_wyslania.txt")
assert not komendy.skrzynka()
open(komendy.SKRZYNKA, "w").write("<b>Podsumowanie</b> test")
out.clear(); assert komendy.skrzynka() and "Podsumowanie" in out[-1] and not os.path.exists(komendy.SKRZYNKA)
komendy.HERE = _stary_here
print("test_komendy (wieczór, skrzynka): OK")
# Evening card extras: journal, monthly accounting, P5 paper, /wyniki, watchdog
import json as _json
k = _json.load(open(komendy.KARTY)); assert k[-1]["decyzja"] == "CZEKAJ" and k[-1]["spy"] == 101.0, k
assert "P5 na niby" in out[-1] or _json.load(open(komendy.P5))["miesiac"] == "2027-01"
r = komendy.rozlicz_karty([{"data": "2027-01-0%d" % d, "decyzja": "CZEKAJ", "spy": 100.0 + d * 0.1} for d in range(1, 6)], "2027-01")
assert "4 decyzji CZEKAJ" in r and "4 z 4" in r, r     # +0.1% a day minus 1.73% cost: every one-day buy loses
p = komendy.p5_miesiac(_dt.date(2027, 2, 1), _f); assert "10 000 zł" in p and "Udział akcji" in p, p
assert komendy.p5_miesiac(_dt.date(2027, 2, 15), _f) == ""   # once a month
_zle = lambda sym, rng="5d": dict(_f(sym, rng), indicators={"quote": [{"close": [100.0] * 30 + [434.0] * 12}]})
assert "błędne dane" in komendy.p5_miesiac(_dt.date(2027, 3, 1), _zle)   # a data error does not move the paper result
assert komendy._wczytaj(komendy.P5, {})["miesiac"] == "2027-02"
assert "Wszystkie testy" in komendy.wyniki_tekst() and len(komendy.wyniki_tekst()) < 4000
import czuwanie
czuwanie.STAN = os.path.join(tempfile.mkdtemp(), "cz.txt")
_t = _dt.datetime(2027, 1, 7, 12, 0, tzinfo=_dt.timezone.utc)
assert not czuwanie.sprawdz(_t, _t - _dt.timedelta(hours=1))
out.clear(); czuwanie.notify.send = lambda t, html=False, **k: out.append(t)
assert czuwanie.sprawdz(_t, _t - _dt.timedelta(hours=5)) and "spóźnia" in out[-1]
assert not czuwanie.sprawdz(_t, _t - _dt.timedelta(hours=6))   # once a day
assert not czuwanie.sprawdz(_t.replace(hour=2), _t - _dt.timedelta(hours=9))   # night: quiet
print("test_komendy (karty, P5, wyniki, czuwanie): OK")
