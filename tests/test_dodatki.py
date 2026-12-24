"""Wykres tygodnia, dziennik CSV, kopia, rynki świata, prognoza i inflacja IKE, rachunek prawdopodobieństwa."""
import datetime as dt, json, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import paper, ike, wykresy, kopia, rynki, notify, statystyki_spolek as ss
import json as _j, tempfile as _t, os as _o; paper.SPOKOJNIE = _o.path.join(_t.mkdtemp(), 's.json'); _j.dump({'wlaczone': False}, open(paper.SPOKOJNIE, 'w'))

tmp = tempfile.mkdtemp()
paper.LEDGER = os.path.join(tmp, "l.json")
trades = [{"symbol": "AAA", "date": "2027-01-04", "time": "10:00", "entry": 100.0, "stop": 99.0, "target": 102.0,
           "exit": 102.0, "shares": 50, "R": 2.0, "usd": 100.0, "why": "cel"},
          {"symbol": "BBB", "date": "2027-01-05", "time": "10:00", "entry": 50.0, "stop": 49.0, "target": 52.0,
           "exit": 49.0, "shares": 50, "R": -1.0, "usd": -50.0, "why": "stop", "kontekst": {"vix": 15}}]
json.dump({"orb": {"open": {}, "closed": trades, "done": {}}, "rotation": {"holdings": [], "month": None, "history": []}},
          open(paper.LEDGER, "w"))
paper._EUR[:] = [1.0]

# the cumulative curve after costs and the drawdown
c = wykresy.krzywa(trades)
assert [d.isoformat() for d, _ in c] == ["2027-01-04", "2027-01-05"]
assert abs(c[0][1] - (100 - (100 + 102) * paper.COST_SIDE * 50)) < 1e-9
assert wykresy.obsuniecie([(0, 10), (1, -5), (2, 3)]) == -15
ike.PLIK = os.path.join(tmp, "ike.json")
wykresy.spy_krzywa = lambda dni, **k: [(d, 10.0 * i) for i, d in enumerate(dni)]
p, a, b, spy = wykresy.rysuj(os.path.join(tmp, "w.png"))
assert len(spy) == len(a)
assert os.path.getsize(p) > 5000

# CSV journal with Polish decimal commas, one row per trade
kopia.HERE = tmp
os.makedirs(os.path.join(tmp, "paper")); json.dump(json.load(open(paper.LEDGER)), open(os.path.join(tmp, "paper", "ledger.json"), "w"))
rows = open(kopia.dziennik(os.path.join(tmp, "d.csv"))).read().splitlines()
assert len(rows) == 3 and "100,0000" in rows[1] and 'vix' in rows[2], rows
assert kopia.sprawdz() == []

# world markets: the background from (mocked) prices
rynki.CACHE = os.path.join(tmp, "k2.json")
rynki.closes = lambda s, rng="1y": [100.0] * 199 + [110.0] if s != "^VIX" else [20.0, 18.0]
k = rynki.kontekst(dzis="2027-01-04", cache=os.path.join(tmp, "k.json"))
assert k["vix"] == 18.0 and k["spx_nad_200"] is True and k["szerokosc_20"] == 1.0, k
assert "wzrostowy" in rynki.panel()

# IKE forecast and the result after inflation
v, left = ike.prognoza(0, 0, 500)
assert left == 60 and abs(v[1] - 34000) < 600 and v[0] < v[1] < v[2]
h = ike.parse_hicp({"value": {"0": 100.0, "1": 102.0}, "dimension": {"time": {"category": {"index": {"2027M01": 0, "2027M02": 1}}}}})
assert abs(ike.realnie(1010, [["2027-01", 1000]], h)[0] - (1010 - 1020)) < 1e-9

# the probability message and the expected value in a buy signal
sent = []
paper.notify.send = lambda t, html=False, **k: sent.append(t) or "test"
o = ss.load_odds()
if o and "monte_carlo" in o:
    paper.szanse(o); assert "Wartość oczekiwana" in sent[-1] and "Kelly" in sent[-1]
m = notify.signal_html("KUP", "AAA", "A", 10, 9, 12, odds=(0.4, 100, "test", {"avg_R": -0.05, "avg_win_R": 1.2, "avg_loss_R": -0.9}))
assert "Wartość oczekiwana: <b>−0,05R</b>" in m and "(ok. −2 USD" in m, m

# a picture goes out as multipart with the chat id and the file
os.environ.update(TELEGRAM_BOT_TOKEN="1:x", TELEGRAM_CHAT_ID="-1")
got = {}
notify._post = lambda url, data, headers=None: got.update(url=url, data=data, h=headers) or (200, '{"ok": true}')
notify.telegram_file(p, "podpis")
assert got["url"].endswith("/sendPhoto") and b'name="photo"; filename="w.png"' in got["data"] and b"podpis" in got["data"]
print("test_dodatki: OK")

# a high VIX adds the warning; the retail analysis helpers keep months straight
rynki.CACHE = os.path.join(tmp, "k3.json")
rynki.closes = lambda s, rng="1y": [100.0] * 199 + [110.0] if s != "^VIX" else [20.0, 31.0]
assert "rynek nerwowy" in rynki.panel()
sys.path.insert(0, os.path.join(ROOT, "sklepy"))
import analiza
assert analiza.poprzedni("2026-01", 2) == "2025-11" and analiza.poprzedni("2026-03", 12) == "2025-03"
s = {"2020-%02d" % m: 100.0 + (20 if m == 12 else 0) for m in range(1, 13)}
prof, _ = analiza.t4(s)
assert prof[12] > 0.15 and prof[1] < 0
print("test_dodatki (VIX, sklepy): OK")

# SPY comparison: 5 000 USD bought the session before the first trading day
import importlib; importlib.reload(wykresy)
c = {dt.date(2027, 1, 1): 100.0, dt.date(2027, 1, 4): 102.0, dt.date(2027, 1, 5): 99.0}
k = wykresy.spy_krzywa([dt.date(2027, 1, 4), dt.date(2027, 1, 5)], closes=c)
assert [round(v) for _, v in k] == [100, -50], k
print("test_dodatki (S&P 500): OK")

# Polish data line: inflation and retail sales year on year, with their month
assert ike.inflacja_rr({"2025-11": 100.0, "2026-11": 103.0}) == ("2026-11", 0.030000000000000027) or \
    abs(ike.inflacja_rr({"2025-11": 100.0, "2026-11": 103.0})[1] - 0.03) < 1e-12
pl = rynki.polska(sprzedaz={"2025-10": 100.0, "2026-10": 102.5}, inflacja=("2026-11", 0.031))
assert pl == ["🧺 inflacja 3,1% (listopad 2026)", "🛒 sprzedaż w sklepach +2,5% rok do roku (październik 2026)"], pl
print("test_dodatki (Polska): OK")

# dividend calendar: 12-month yield, usual month, the "soon" list
import dywidendy
dz = dt.date(2027, 5, 10)
div = [(dt.date(2024, 6, 3), 2.0), (dt.date(2025, 6, 2), 2.5), (dt.date(2026, 6, 1), 3.0)]
o = dywidendy.opis(div, 50.0, dzis=dz)
assert abs(o["stopa"] - 0.06) < 1e-12 and o["miesiac"] == 6 and o["ostatnia"] == div[-1]
txt = dywidendy.tabela({"PZU": o}, dzis=dz)
assert "🟢 PZU: <b>6,0%</b>" in txt and "w tym lub następnym miesiącu: PZU" in txt, txt
print("test_dodatki (dywidendy): OK")

# StockTwits mood: echo table and the 60-session gate
sys.path.insert(0, os.path.join(ROOT, "nastroje"))
import analiza_nastrojow as na
dane = {"2027-01-04": {"AAA": {"wzrost": 9, "spadek": 1, "wpisy": 20, "pelne": True},
                       "BBB": {"wzrost": 2, "spadek": 8, "wpisy": 15, "pelne": True}}}
nad = {"AAA": {"2027-01-04": 0.02, "2027-01-05": 0.01}, "BBB": {"2027-01-04": -0.03, "2027-01-05": 0.0}}
txt = na.raport(dane, nad)
assert "<b>90%</b> oznaczonych wpisów na wzrost" in txt and "<b>20%</b> na wzrost" in txt and "1/60" in txt, txt
print("test_dodatki (nastroje): OK")

# catalysts: the week ahead, Fed hour across daylight saving, the reaction measure; the environment light
sys.path.insert(0, os.path.join(ROOT, "katalizatory"))
import katalizatory as kt
kt.PLIK = os.path.join(tmp, "reakcje.json")
w = "\n".join(kt.tydzien(dt.date(2027, 3, 15)))
assert "Fed: decyzja o stopach w USA (19:00 w Polsce)" in w and "EBC" in w, w
assert "(20:00 w Polsce)" in "\n".join(kt.tydzien(dt.date(2027, 1, 25)))
c = {dt.date(2027, 1, 1) + dt.timedelta(days=i): 100.0 + (i % 2) for i in range(25)}
c[dt.date(2027, 1, 26)] = c[dt.date(2027, 1, 25)] * 1.05
r = kt.reakcja(c, dt.date(2027, 1, 26))
assert r["zmiana"] == 0.05 and r["razy"] > 4, r
assert "🟢 sprzyjające" in rynki.srodowisko({"spx_nad_50": True, "spx_nad_200": True, "szerokosc_20": .7, "vix": 14})
assert "🔴 trudne" in rynki.srodowisko({"spx_nad_50": False, "spx_nad_200": False, "szerokosc_20": .3, "vix": 31})
print("test_dodatki (katalizatory, środowisko): OK")

# shadow variants: the filters pick the right trades and the verdict waits for 60 sessions
sys.path.insert(0, os.path.join(ROOT, "cien"))
import cien
import backtest as bt
def _bar(t, o, h, l, c):
    return (t, o, h, l, c, 1000)
def _sesja(d, wybicie_o):
    t0 = dt.datetime.combine(d, dt.time(9, 30), tzinfo=bt.NY)
    bars = [_bar(t0 + dt.timedelta(minutes=5 * i), 100, 101, 99, 100) for i in range(78)]
    i = int((dt.datetime.combine(d, wybicie_o) - dt.datetime.combine(d, dt.time(9, 30))).total_seconds() // 300) - 1
    bars[i] = _bar(bars[i][0], 100, 102, 100, 101.5)
    bars[i + 1] = _bar(bars[i + 1][0], 101.5, 105, 101.5, 104.8)
    return bars
d1, d2 = dt.date(2026, 12, 30), dt.date(2026, 12, 31)   # Wednesday, Thursday
ses = {"AAPL": {d1: _sesja(d1, dt.time(11, 0)), d2: _sesja(d2, dt.time(10, 0))}}
tlo = {dt.date(2026, 12, 29): {"swiatlo": "🚦 🟢 sprzyjające", "nad20": True},
       dt.date(2026, 12, 30): {"swiatlo": "🚦 🔴 trudne", "nad20": False}}
w = cien.policz(sesje=ses, tlo=tlo, branze={"AAPL": "Technology"})
n = {v: x["n"] for v, x in w["warianty"].items()}
assert n["V0"] == 2 and n["V2"] == 1 and n["V3"] == 1 and n["V1"] == 1 and n["V6"] == 1, n
assert w["warianty"]["V0"]["sredni_R"] > 0 and "Za wcześnie" in cien.raport(w)
print("test_dodatki (warianty w cieniu): OK")

# spread estimator: prices bouncing between bid 99.95 and ask 100.05 give about 0.1%; a flat line gives 0
sys.path.insert(0, os.path.join(ROOT, "spread"))
import spread as sp
odb = [(None, 100, 100.05, 99.95, 100.05 if i % 2 else 99.95, 1) for i in range(40)]
assert 0.0007 < sp.dzienny(odb) < 0.0013, sp.dzienny(odb)
assert sp.dzienny([(None, 100, 100, 100, 100, 1)] * 40) == 0.0
print("test_dodatki (spread): OK")

# knowledge report: rotates through tests that have a plain-language conclusion; registry counts tries
import raport_wiedzy, rejestr
r = rejestr.wczytaj()
a, b = raport_wiedzy.tekst(dt.date(2027, 1, 5), r), raport_wiedzy.tekst(dt.date(2027, 2, 5), r)
assert "💡 Wniosek" in a and a != b and "Rejestr testów" in a
assert rejestr.podsumowanie(r)["prob"] > 100
print("test_dodatki (raport wiedzy, rejestr): OK")

# quiet mode and the ORB end rule: silenced buy/sell messages are only printed
paper.CISZA, paper.ORB_CISZA = os.path.join(tmp, "cisza.json"), os.path.join(tmp, "orb_cisza.json")
assert paper.wyciszone() is None
json.dump({"wlaczone": True}, open(paper.CISZA, "w"))
assert "tryb cichy" in paper.wyciszone()
wyslane = []
_stare = paper.say
paper.say = lambda t, html=False: wyslane.append(t)
paper.say_sygnal("KUP test", html=True)
assert wyslane == []
json.dump({"wlaczone": False}, open(paper.CISZA, "w"))
paper.say_sygnal("KUP test", html=True)
assert wyslane == ["KUP test"]
json.dump({"wlaczone": True}, open(paper.ORB_CISZA, "w"))
assert "zakończony" in paper.wyciszone()
paper.say = _stare
print("test_dodatki (cisza, koniec ORB): OK")

# Friday lessons: IKE course, then the investor school, then the usual lessons
import lekcje
assert "Kurs IKE, lekcja 1" in lekcje.lekcja(dt.date(2027, 1, 8))
assert "Szkoła inwestora, lekcja 1 z 24" in lekcje.lekcja(dt.date(2027, 3, 5))
assert "Lekcja tygodnia" in lekcje.lekcja(dt.date(2027, 9, 3))
print("test_dodatki (lekcje i szkoła): OK")

# results warning near the estimated date, holiday mode
import poranek, tempfile as _tf
poranek.WYNIKI = os.path.join(_tf.mkdtemp(), "w.json")
json.dump({"z_dnia": "2027-01-04", "spolki": {"JPM": {"ostatnie": "2026-10-13", "szacunek": "2027-01-12"}}},
          open(poranek.WYNIKI, "w"))
assert "Wyniki spółki" in poranek.wyniki_blisko("JPM", dt.date(2027, 1, 10))
assert poranek.wyniki_blisko("JPM", dt.date(2027, 1, 25)) is None and poranek.wyniki_blisko("AAPL") is None
assert poranek.wyniki_tygodnia(dt.date(2027, 1, 8)) == ["JPM"]
paper.URLOP = os.path.join(_tf.mkdtemp(), "u.json")
json.dump({"do": "2027-01-20"}, open(paper.URLOP, "w"))
assert paper.urlop(dt.date(2027, 1, 15)) and paper.urlop(dt.date(2027, 1, 21)) is None
print("test_dodatki (wyniki, urlop): OK")
