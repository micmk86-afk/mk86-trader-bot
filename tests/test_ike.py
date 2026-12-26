"""Test asystenta IKE na sztucznych cenach: wpłaty, podział, ostrzeżenia 5% i 10%."""
import datetime as dt, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ike

def main():
    ike.PLIK = os.path.join(tempfile.mkdtemp(), "ike.json")
    sent = []
    ike.notify.send = lambda t, html=False, **k: sent.append(t) or "test"
    px = {"VWCE.DE": 600.0, "ETFBTBSP.WA": 230.0, "ETFBCASH.WA": 600.0}
    ike.ceny_pln = lambda syms: dict(px)
    ike.dzien(dt.date(2026, 12, 24)); assert not sent, sent   # before the plan starts: nothing
    assert "Następna wpłata 11.01.2027" in ike.krotko(dt.date(2026, 12, 24))
    ike.dzien(dt.date(2027, 1, 9))                    # before the deposit day: nothing
    assert not sent, sent
    ike.dzien(dt.date(2027, 1, 11))                   # 10th was a Sunday-like miss: first working day after
    assert len(sent) == 1 and "dzień wpłaty" in sent[0], sent
    c = ike.wczytaj(); v = ike.wartosc(c, px)
    assert abs(v - 500) < 1e-6, v
    ike.dzien(dt.date(2027, 1, 12))                   # same month: no second reminder
    assert len(sent) == 1
    px["VWCE.DE"] *= 1.5                              # stocks up: next money should go to bonds/cash only
    ike.dzien(dt.date(2027, 2, 10))
    c = ike.wczytaj()
    assert c["stan"]["jednostki"]["VWCE.DE"] * 1 == c["stan"]["jednostki"]["VWCE.DE"]
    share = c["stan"]["jednostki"]["VWCE.DE"] * px["VWCE.DE"] / ike.wartosc(c, px)
    assert abs(share - 0.25) < 0.01, share            # contribution restored the 25% weight
    for k in px: px[k] *= 0.94                        # -6%: one warning
    ike.dzien(dt.date(2027, 2, 15)); assert "spadek portfela 6%" in sent[-1], sent[-1]
    n = len(sent); ike.dzien(dt.date(2027, 2, 16)); assert len(sent) == n   # no repeat
    for k in px: px[k] *= 0.95                        # about -10.7%: the limit message
    ike.dzien(dt.date(2027, 2, 17)); assert "⛔" in sent[-1], sent[-1]
    for k in px: px[k] *= 1.25                        # recovery to a new peak resets the alerts
    ike.dzien(dt.date(2027, 2, 18)); assert ike.wczytaj()["stan"]["alerty"] == []
    ike.stan(); assert "stan portfela" in sent[-1] and "🎯 Cel 30 000 zł: ▓░" in sent[-1]
    assert "Przewalutowanie w XTB (0,5% na ETF-ach w euro): ok. 0,62 zł" in sent[0], sent[0]
    assert any("Seria: 2 miesiące" in t for t in sent) and any("Kamień milowy: 1 000 zł" in t for t in sent), sent
    assert "Wpłacone w 2027: 1 000,00 zł" in sent[2] or any("Wpłacone w 2027: 1 000,00 zł" in t for t in sent), sent
    n = len(sent); ike.dzien(dt.date(2027, 3, 1)); assert len(sent) == n + 1 and "raport miesięczny" in sent[-1]
    ike.dzien(dt.date(2027, 3, 2)); assert len(sent) == n + 1               # one report a month
    ike.dzien(dt.date(2027, 12, 10)); assert "ostatnia wpłata liczona do limitu 2027" in sent[-1], sent[-1]
    c = ike.wczytaj(); del c["stan"]["wplaty_rok"]; del c["limity"]; ike.zapisz(c)
    assert ike.wczytaj()["stan"]["wplaty_rok"] == {} and "2027" in ike.wczytaj()["limity"]   # older file still loads
    print("test_ike: OK,", len(sent), "wiadomości")
    print(sent[1])

if __name__ == "__main__":
    main()

# a stale index is extended with the monthly rates
h = ike.przedluz({"2025-11": 100.0, "2025-12": 101.0}, {"2025-12": 0.9, "2026-01": 1.0, "2026-02": 0.5})
assert abs(h["2026-01"] - 102.01) < 1e-9 and abs(h["2026-02"] - 102.52005) < 1e-6 and len(h) == 4
print("test_ike (przedłużenie inflacji): OK")

# currency effect, yearly review and the February PIT reminder
c = ike.wczytaj(); c["stan"]["jednostki"] = {"VWCE.DE": 2.0}; c["stan"]["kurs_zakupu"] = {"VWCE.DE": 4.0}
ike.KURS["VWCE.DE"] = 4.4
assert abs(ike.z_waluty(c, {"VWCE.DE": 440.0}) - 80.0) < 1e-6
c["stan"]["historia"] = [["2027-01-15", 500, 500], ["2027-12-30", 6300, 6000]]
assert "przegląd roku 2027" in ike.przeglad_roku(c, 2027)
c["stan"]["wplaty_rok"] = {"2027": 6000}
assert ike.przypomnienie_pit(c, dt.date(2028, 2, 14)) and ike.przypomnienie_pit(c, dt.date(2028, 2, 15)) is None
print("test_ike (waluta, przegląd roku, PIT): OK")

# /kupione corrects units, savings comparison, calendar, crisis plan in alerts
c = ike.wczytaj()
c["stan"]["jednostki"] = {"VWCE.DE": 1.0, "ETFBTBSP.WA": 0.0, "ETFBCASH.WA": 0.0}
c["stan"]["ostatni_plan"] = {"miesiac": "2027-01", "kupione": False,
                             "pozycje": {"VWCE.DE": [125.0, 125.0], "ETFBTBSP.WA": [175.0, 100.0], "ETFBCASH.WA": [200.0, 400.0]}}
t = ike.potwierdz_zakup(c, ["VWCE", "250"])
assert "poprawione" in t and abs(c["stan"]["jednostki"]["VWCE.DE"] - 2.0) < 1e-9, (t, c["stan"]["jednostki"])
assert "Nie rozumiem" in ike.potwierdz_zakup(c, ["ABC", "10"])
c["stan"]["wplaty_lista"] = [["2027-01", 500]]
assert 515 < ike.lokata(c, dt.date(2028, 1, 10)) < 517   # 4% minus 19% tax for a year
ics = ike.kalendarz_ics(c, 2027)
assert ics.count("BEGIN:VEVENT") == 12 and "DTSTART;VALUE=DATE:20270111" in ics   # 10.01.2027 is a Sunday
assert len(c["plan_kryzysowy"]) >= 3
print("test_ike (kupione, lokata, kalendarz): OK")
assert any("stop-loss" in x for x in ike.wczytaj()["plan_kryzysowy"])   # the crisis plan forbids ETF stop-losses
print("test_ike (plan na kryzys): OK")

# holidays, day-before reminder, /kwota, /historia, real price in /kupione, first-quarter review
assert ike.wielkanoc(2027) == dt.date(2027, 3, 28) and ike.wielkanoc(2026) == dt.date(2026, 4, 5)
assert not ike.roboczy(dt.date(2027, 11, 11)) and not ike.roboczy(dt.date(2027, 3, 29)) and ike.roboczy(dt.date(2027, 3, 30))
c = ike.wczytaj()
c["stan"].update({"ostatnia_wplata": "", "wplaty_zl": 0, "wplaty_lista": [], "historia": []})
assert ike.nastepna_wplata(c, dt.date(2027, 11, 9)) == dt.date(2027, 11, 10)
ike.PLIK = os.path.join(tempfile.mkdtemp(), "ike.json")
ceny = {s: 100.0 for s in c["podzial"]}
m = ike.przed_wplata(c, dt.date(2027, 1, 8), ceny)
assert len(m) == 1 and "Jutro (11.01)" in m[0] and "500,00 zł" in m[0], m
assert ike.przed_wplata(c, dt.date(2027, 1, 8), ceny) == []                      # once a month
c["stan"].pop("przypomnienie_przelew", None)
t = ike.ustaw_kwote(c, ["300"], dt.date(2027, 1, 8))
assert "300,00 zł" in t and c["stan"]["kwota_jednorazowa"] == {"2027-01": 300.0}
assert "300,00 zł" in ike.przed_wplata(c, dt.date(2027, 1, 8), ceny)[0]
ike.ustaw_kwote(c, ["500"], dt.date(2027, 1, 8)); assert c["stan"]["kwota_jednorazowa"] == {}
c["stan"]["wplaty_lista"] = [["2027-01", 500]]; c["stan"]["historia"] = [["2027-01-11", 500.0, 500]]
assert ike.historia_csv(c).count("\n") == 3
c["stan"]["jednostki"] = {"VWCE.DE": 1.0, "ETFBTBSP.WA": 0.0, "ETFBCASH.WA": 0.0}
c["stan"]["ostatni_plan"] = {"miesiac": "2027-01", "kupione": False,
                             "pozycje": {"VWCE.DE": [125.0, 125.0], "ETFBTBSP.WA": [175.0, 100.0], "ETFBCASH.WA": [200.0, 400.0]}}
t = ike.potwierdz_zakup(c, ["VWCE", "125@127,5"])
assert "+2,00%" in t and abs(c["stan"]["jednostki"]["VWCE.DE"] - (1.0 - 1 + 125 / 127.5)) < 1e-9, t
c["stan"]["wplaty_zl"] = 1500
assert "pierwszy kwartał" in ike.podsumowanie_kwartalu(c, dt.date(2027, 4, 1), {s: 0.0 for s in c["podzial"]})
assert ike.podsumowanie_kwartalu(c, dt.date(2027, 4, 2), ceny) is None
print("test_ike (święta, przelew, kwota, historia, cena, kwartał): OK")
import datetime as _dt, json as _json
_c = _json.loads(_json.dumps(ike.DOMYSLNE))
_w = [d for d in range(4, 12) if any("Pierwsza wpłata" in m for m in ike.przed_wplata(_c, _dt.date(2027, 1, d), {s: 1.0 for s in _c["podzial"]}))]
assert _w == [5], _w   # the guide goes out once, three working days before the first deposit
print("test_ike (ściąga pierwszej wpłaty): OK")
# GUS fallback index: grows with yearly CPI, so a deposit made earlier is worth more in today's prices
_g = ike.gus_indeks()
assert _g and _g["2023-12"] > _g["2022-12"] * 1.10 and ike.realnie(1000, [("2022-01", 1000)], _g)[0] < 0
print("test_ike (inflacja GUS zapasowo): OK")
# "wait" notes: on every buy signal, in the purchase reminder and in the drop alert texts (krach/WYNIKI.md)
import notify as _n
assert "czekaj" in _n.signal_html("KUP", "XOM", "Exxon", 100, 99, 102) and "czekaj" not in _n.signal_html("SPRZEDAJ", "XOM", "Exxon", 100)
assert "czekaj" in ike.CZEKAJ_ZAKUP.lower() and "czekać" in ike.CZEKAJ_KRACH
print("test_ike (czekaj): OK")
assert "Krach" in ike.KRACH_TESTY and "porada" in ike.KRACH_TESTY
print("test_ike (krach): OK")
