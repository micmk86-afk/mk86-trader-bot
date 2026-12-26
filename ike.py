#!/usr/bin/env python3
"""Asystent planu IKE/IKZE: przypomnienie w dniu wpłaty, podział na ETF-y, ostrzeżenie przy spadku.

  python3 ike.py dzien    codziennie: w dniu wpłaty (albo pierwszym dniu roboczym po nim) wysyła, co kupić;
                          zawsze sprawdza spadek portfela od szczytu i ostrzega przy 5% i przy 10%
  python3 ike.py stan     wysyła stan portfela: wartość, wpłaty, zysk, spadek od szczytu, podział
  python3 ike.py kupione SYMBOL JEDNOSTKI   poprawka, gdy kupiłeś inaczej niż w przypomnieniu

Ustawienia i stan: prywatne/ike.json (poza publicznym repozytorium, patrz prywatne.py). Bot nie składa zleceń: zakłada, że kupiłeś to, co podpowiedział
(model portfela), dopóki nie poprawisz tego komendą „kupione”.

Podział: nowe wpłaty idą najpierw tam, gdzie brakuje do docelowych proporcji (tak przywracają podział
robo-doradcy), więc zwykle nie trzeba niczego sprzedawać.
Spadek liczony jest jak wynik funduszu (jednostki portfela), więc wpłaty go nie zaciemniają.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

import notify

HERE = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(HERE, "prywatne", "ike.json")   # private: not in the public repo (prywatne.py)
DOMYSLNE = {
    "dzien_wplaty": 10,
    "start": "2027-01-01",   # pierwsza wpłata w styczniu 2027 (wcześniej żadnych przypomnień)
    "kwota_zl": 500,
    # 25% akcje świata, 75% bezpieczna część: polskie obligacje skarbowe i gotówka w złotych (ETFBCASH).
    # Od 25.12.2026 ETFBCASH zamiast XEON (euro-gotówki): w historii 2008–2026 przekroczenia limitu 10% brały się
    # z kursu euro; z gotówką w zł 0 z 172 okien 5-letnich ponad 10% (plan5/WYNIKI_LACZNE.md, DECYZJA.md).
    "podzial": {"VWCE.DE": 0.25, "ETFBTBSP.WA": 0.35, "ETFBCASH.WA": 0.40},
    "nazwy": {"VWCE.DE": "Vanguard FTSE All-World (akcje całego świata)",
              "ETFBTBSP.WA": "Beta ETF Obligacji Skarbowych (polskie obligacje)",
              "ETFBCASH.WA": "Beta ETF Obligacji 6M (gotówka w złotych)"},
    "progi_spadku": [0.05, 0.07, 0.10],   # 7%: early warning before the 10% limit
    # roczne limity wpłat (obwieszczenia MRPiPS): IKE, IKZE dla osób bez działalności
    "limity": {"2026": {"IKE": 28260, "IKZE": 11304}, "2027": {"IKE": 30099, "IKZE": 12039.60}},
    "stan": {"jednostki": {}, "wplaty_zl": 0.0, "jednostki_portfela": 0.0, "szczyt_ceny": 0.0,
             "ostatnia_wplata": None, "alerty": [], "wplaty_rok": {}, "raport_miesiac": None,
             "seria": 0, "kamienie": []},
    "cel_zl": 30000,   # 500 zł × 12 miesięcy × 5 lat
    "kamienie_zl": [1000, 5000, 10000, 20000, 30000],
    # 4: what to do in a fall, written calmly in advance (shown with every drawdown alert and by /kryzys)
    "plan_kryzysowy": ["Nie sprzedaję w panice: spadki o 10–20% zdarzają się co kilka lat, a plan trwa 5 lat.",
                       "Wpłacam dalej 500 zł: przy spadku za tę samą kwotę kupuję więcej jednostek.",
                       "Nie sprawdzam konta codziennie; wystarczy raport miesięczny i piątkowa linijka. Częste "
                       "patrzenie na spadki kusi, żeby coś zrobić, a w tym planie najlepiej nie robić nic.",
                       "Nie ustawiam stop-lossów na ETF-ach w IKE: przy szerokim koszyku sprzedają na dołku tuż przed "
                       "odbiciem, a w naszych testach zwykle obniżały wynik. Spadek ogranicza podział (25% akcji), "
                       "nie automatyczna sprzedaż.",
                       "Podział zmieniam tylko spokojnie, po co najmniej tygodniu, i tylko jeśli spadek był dla mnie za duży "
                       "(sprawdzam /podzial).",
                       "Poduszka finansowa jest poza IKE, więc nie muszę niczego wypłacać."],
    # 5: comparison with a savings account; an assumption, change it to your bank's real rate
    "lokata_proc": 4.0,
}


# krach/WYNIKI.md and godzina/WYNIKI.md (26.12.2026): how long waiting usually takes.
CZEKAJ_ZAKUP = ("⏳ <b>Po zakupie czekaj.</b> Akcje świata w złotych były na plus po roku w ok. 9 na 10 przypadków, po 2 latach "
                "prawie zawsze; cały plan 25/35/40 skończył na plus każde 5-letnie okno od 2008. Krótkie spadki są normalne.")
CZEKAJ_KRACH = ("⏳ <b>Na odrobienie trzeba czekać.</b> Po spadku akcji świata (w zł) o 20% połowa strat wracała typowo po ok. "
                "3 miesiącach, całość po ok. 10 (najdłużej ok. roku); w USA i na GPW bywało dłużej (USA: połowa ok. rok, "
                "całość ok. 3 lata). Spadek o 20% rzadko był dnem, a kupowanie „na dnie” ani gra na spadek nie dawały w testach "
                "przewagi – regularne wpłaty same kupują taniej.")

KRACH_TESTY = ("📉 <b>Krach – co pokazały testy 30 lat (krach/WYNIKI.md):</b>\n"
               "• Kiedy kupić? Kupno „na dnie” po spadku o 20–40% ani przy panice (VIX > 30) nie dawało większej szansy zysku niż zwykły dzień.\n"
               "• Kiedy sprzedać? Ucieczka do gotówki pod średnią 200 dni chroniła w długich bessach, ale w 2010–2026 kosztowała ok. 4 pkt rocznie.\n"
               "• Zarabianie na spadku (CFD na spadek): 18–20 prób, tylko 3 na plus, suma mocno na minusie.\n"
               "• Zapowiedź krachu (odwrócona krzywa): ostrzeżenie bez daty, nie sygnał.\n"
               "• Ile czekać na szczyt (indeks kraju, mediana): po −10% ok. 5 mies., po −20% ok. 1,5 roku, po −30% ok. 2,5 roku, po −50% ok. 4–5 lat.\n"
               "• Sprzedaż po zysku +10…+90% zawsze przegrywała z trzymaniem przez 3 lata.\n"
               "Najlepiej działało: stały podział, regularne wpłaty i czekanie. <i>To informacja, nie porada inwestycyjna.</i>")


def _uzupelnij(c):
    """Older ike.json files lack the newer keys."""
    d = json.loads(json.dumps(DOMYSLNE))
    for k, v in d.items():
        c.setdefault(k, v)
    for k, v in d["stan"].items():
        c["stan"].setdefault(k, v)
    # 25.12.2026: XEON replaced by ETFBCASH (same 40% weight), only while no XEON units were bought
    if "XEON.DE" in c["podzial"] and not c["stan"].get("jednostki", {}).get("XEON.DE"):
        c["podzial"] = {("ETFBCASH.WA" if s == "XEON.DE" else s): w for s, w in c["podzial"].items()}
        c.setdefault("nazwy", {}).pop("XEON.DE", None)
        c["nazwy"]["ETFBCASH.WA"] = DOMYSLNE["nazwy"]["ETFBCASH.WA"]
    return c


def wczytaj():
    if os.path.exists(PLIK):
        with open(PLIK) as f:
            return _uzupelnij(json.load(f))
    return json.loads(json.dumps(DOMYSLNE))


def zapisz(c):
    os.makedirs(os.path.dirname(PLIK), exist_ok=True)
    with open(PLIK, "w") as f:
        json.dump(c, f, indent=1, ensure_ascii=False)


def _meta(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=5d&interval=1d" % sym
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())["chart"]["result"][0]["meta"]


KURS = {}   # symbol -> exchange rate to PLN used for its latest price (1.0 for PLN)


def ceny_pln(symbole):
    """Ostatnia cena każdego ETF-u w złotych (EUR przeliczane po bieżącym kursie EUR/PLN)."""
    kursy = {"PLN": 1.0}
    out = {}
    for s in symbole:
        m = _meta(s)
        cur = m.get("currency", "PLN")
        if cur not in kursy:
            kursy[cur] = _meta("%sPLN=X" % cur)["regularMarketPrice"]
        out[s] = m["regularMarketPrice"] * kursy[cur]
        KURS[s] = kursy[cur]
    return out


def z_waluty(c, ceny):
    """Part of the value that comes only from the exchange rate since purchase (zł), or None without data."""
    kz = c["stan"].get("kurs_zakupu", {})
    out, jest = 0.0, False
    for s, j in c["stan"]["jednostki"].items():
        if s in kz and KURS.get(s) and KURS[s] != 1.0 and j:
            out += j * ceny[s] * (1 - kz[s] / KURS[s]); jest = True
    return out if jest else None


def zl(x):
    return "{:,.2f} zł".format(x).replace(",", " ").replace(".", ",")


def wartosc(c, ceny):
    return sum(j * ceny[s] for s, j in c["stan"]["jednostki"].items())


def pasek(x, cel, n=10):
    """▓▓▓░░░░░░░ 30% — progress toward the goal."""
    f = max(0.0, min(1.0, x / cel)) if cel else 0
    k = max(1, int(round(f * n))) if f > 0 else 0
    return "▓" * k + "░" * (n - k) + " %d%%" % round(100 * f)


def postep(c):
    st = c["stan"]
    return "🎯 Cel %s: %s wpłacone %s" % (zl(c["cel_zl"]).replace(",00", ""), pasek(st["wplaty_zl"], c["cel_zl"]),
                                       zl(st["wplaty_zl"]).replace(",00", ""))


def wielkanoc(rok):
    """Easter Sunday (Gregorian, anonymous algorithm)."""
    a, b, c = rok % 19, rok // 100, rok % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 19 * l) // 433
    mies = (h + l - 7 * m + 90) // 25
    return dt.date(rok, mies, (h + l - 7 * m + 33 * mies + 19) % 32)


def swieta_gpw(rok):
    """Days the Warsaw exchange is closed besides weekends (fixed holidays, Good Friday, Easter Monday, Corpus Christi,
    Christmas Eve and New Year's Eve)."""
    w = wielkanoc(rok)
    stale = [(1, 1), (1, 6), (5, 1), (5, 3), (8, 15), (11, 1), (11, 11), (12, 24), (12, 25), (12, 26), (12, 31)]
    return {dt.date(rok, m, d) for m, d in stale} | {w - dt.timedelta(days=2), w + dt.timedelta(days=1),
                                                      w + dt.timedelta(days=60)}


def roboczy(d):
    return d.weekday() < 5 and d not in swieta_gpw(d.year)


def nastepna_wplata(c, dzis):
    """The next deposit reminder date (the deposit day, moved to Monday at a weekend)."""
    dzis = max(dzis, dt.date.fromisoformat(c.get("start", "2000-01-01")))
    y, m = dzis.year, dzis.month
    if c["stan"]["ostatnia_wplata"] == dzis.strftime("%Y-%m") or dzis.day > c["dzien_wplaty"]:
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    d = dt.date(y, m, c["dzien_wplaty"])
    while not roboczy(d):
        d += dt.timedelta(days=1)
    return d


def krotko(dzis=None):
    """One line for the daily summary: 'nothing to do today' with progress, or 'today is the deposit day'."""
    dzis = dzis or dt.date.today()
    c = wczytaj()
    if czy_dzien_wplaty(c, dzis):
        return "💰 <b>IKE/IKZE: dziś dzień wpłaty</b> – szczegóły w osobnej wiadomości"
    tydzien = ""
    h = c["stan"].get("historia", [])
    if dzis.weekday() == 4 and len(h) >= 2:
        tydz = [x for x in h if x[0] <= (dzis - dt.timedelta(days=7)).isoformat()]
        if tydz:
            zmiana = (h[-1][1] - h[-1][2]) - (tydz[-1][1] - tydz[-1][2])   # change without the new deposits
            tydzien = "\n📆 Tydzień: wartość %s, zmiana %s%s" % (zl(h[-1][1]), "+" if zmiana >= 0 else "", zl(zmiana))
    return "✅ IKE/IKZE: dziś nic nie musisz robić. Następna wpłata %s\n%s%s" % (
        nastepna_wplata(c, dzis).strftime("%d.%m.%Y"), postep(c), tydzien)


def plan_zakupu(c, ceny):
    """Kwoty w zł na każdy ETF: najpierw uzupełnij to, czego brakuje do docelowego podziału."""
    kwota, w = c["kwota_zl"], c["podzial"]
    teraz = {s: c["stan"]["jednostki"].get(s, 0) * ceny[s] for s in w}
    cel = {s: (sum(teraz.values()) + kwota) * w[s] for s in w}
    brak = {s: max(0.0, cel[s] - teraz[s]) for s in w}
    suma = sum(brak.values())
    return {s: kwota * brak[s] / suma for s in w} if suma > 0 else {s: kwota * w[s] for s in w}


def czy_dzien_wplaty(c, dzis):
    """Dzień wpłaty albo pierwszy dzień roboczy po nim, raz w miesiącu."""
    return (dzis >= dt.date.fromisoformat(c.get("start", "2000-01-01")) and roboczy(dzis) and dzis.day >= c["dzien_wplaty"]
            and c["stan"]["ostatnia_wplata"] != dzis.strftime("%Y-%m"))


def wyslij(tekst):
    try:
        print("IKE: wysłano (%s)" % notify.send(tekst, html=True, kanal="ike"))   # never the text: public log
    except RuntimeError as e:
        print("IKE: nie wysłano (%s)" % e)
        raise SystemExit(1)


def dzien(dzis=None):
    dzis = dzis or dt.date.today()
    c = wczytaj()
    st = c["stan"]
    ceny = ceny_pln(c["podzial"])
    msgs = []
    stala_kwota = c["kwota_zl"]
    if czy_dzien_wplaty(c, dzis):
        c["kwota_zl"] = st.get("kwota_jednorazowa", {}).get(dzis.strftime("%Y-%m"), stala_kwota)   # /kwota
        plan = plan_zakupu(c, ceny)
        wart0 = wartosc(c, ceny)
        cena_j = wart0 / st["jednostki_portfela"] if st["jednostki_portfela"] else 1.0
        st["ostatni_plan"] = {"miesiac": dzis.strftime("%Y-%m"), "kupione": False,
                              "pozycje": {s_: [kw_, ceny[s_]] for s_, kw_ in plan.items()}}
        L = ["💰 <b>IKE/IKZE: dzień wpłaty</b> (%s)" % dzis.strftime("%d.%m.%Y"), "",
             "Wpłać %s i kup:" % zl(c["kwota_zl"])]
        for s, kw in plan.items():
            if kw < 0.01:
                continue
            j = kw / ceny[s]
            if KURS.get(s):   # weighted average exchange rate of the purchases (to show the currency effect)
                stare = st["jednostki"].get(s, 0)
                kz = st.setdefault("kurs_zakupu", {})
                kz[s] = (kz.get(s, KURS[s]) * stare + KURS[s] * j) / (stare + j)
            st["jednostki"][s] = st["jednostki"].get(s, 0) + j
            L.append("🔵 <b>%s</b> (%s): %s ≈ %s jedn. po %s" % (
                notify.esc(c["nazwy"].get(s, s)), notify.esc(s.split(".")[0]), zl(kw),
                ("%.4f" % j).replace(".", ","), zl(ceny[s])))
        L.append("🛒 Kupuj zleceniem z limitem (cena podana wyżej, ewentualnie o grosz wyżej), nie „po każdej cenie”: "
                 "ETFBTBSP ma mały obrót na GPW, więc zlecenie bez limitu może kupić drożej.")
        st["jednostki_portfela"] += c["kwota_zl"] / cena_j
        prev_m = (dzis.replace(day=1) - dt.timedelta(days=1)).strftime("%Y-%m")
        st["seria"] = st.get("seria", 0) + 1 if st["ostatnia_wplata"] == prev_m else 1
        st["wplaty_zl"] += c["kwota_zl"]
        st.setdefault("wplaty_lista", []).append([dzis.strftime("%Y-%m"), c["kwota_zl"]])
        st["ostatnia_wplata"] = dzis.strftime("%Y-%m")
        rok = str(dzis.year)
        st["wplaty_rok"][rok] = st["wplaty_rok"].get(rok, 0) + c["kwota_zl"]
        lim = c["limity"].get(rok)
        if lim:  # A5: the yearly deposit limit (the plan's deposits go to IKE first, then IKZE)
            L += ["", "📏 Wpłacone w %s: %s; limit IKE %s, IKZE %s" % (
                rok, zl(st["wplaty_rok"][rok]), zl(lim["IKE"]), zl(lim["IKZE"]))]
            if dzis.month == 12:
                L.append("To ostatnia wpłata liczona do limitu %s. Wpłata na IKZE do 31.12 obniża podatek za ten rok "
                         "(odliczenie w PIT)." % rok)
        fx = sum(kw for sym, kw in plan.items() if not sym.endswith(".WA")) * 0.005
        st["koszty_fx_zl"] = st.get("koszty_fx_zl", 0.0) + fx
        if fx >= 0.01:   # XTB converts PLN to EUR for ETFs quoted in euro, at 0.5%
            L.append("💱 Przewalutowanie w XTB (0,5%% na ETF-ach w euro): ok. %s" % zl(fx))
        L += ["", postep(c)]
        if st["seria"] >= 2:
            n = st["seria"]
            word = "miesiące" if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else "miesięcy"
            L.append("💪 Seria: %d %s wpłat z rzędu" % (n, word))
        for k in c["kamienie_zl"]:
            if st["wplaty_zl"] >= k and k not in st["kamienie"]:
                st["kamienie"].append(k)
                L.append("🎉 <b>Kamień milowy: %s wpłacone!</b> Regularność to Twoja najmocniejsza strona." % zl(k).replace(",00", ""))
        L += ["", "<i>Kwoty uzupełniają najpierw to, czego brakuje do podziału 25% akcje / 75% obligacje i gotówka. "
              "W XTB kupisz ułamkowe jednostki planem inwestycyjnym; sprawdź, czy ETF jest dostępny na Twoim IKE/IKZE. "
              "Po zakupie odpisz /kupione, a jeśli kupisz inne kwoty: /kupione VWCE 120 TBSP 180 CASH 200.</i>",
              "", CZEKAJ_ZAKUP]
        if c["kwota_zl"] != stala_kwota:
            L.insert(1, "✏️ W tym miesiącu kwota jednorazowa (/kwota); od następnego wraca %s." % zl(stala_kwota))
        c["kwota_zl"] = stala_kwota
        msgs.append("\n".join(L))
    msgs += przed_wplata(c, dzis, ceny)
    rynek = alarm_rynku(c, ceny, dzis)
    if rynek:
        msgs.append(rynek)
    kwartal = podsumowanie_kwartalu(c, dzis, ceny)
    if kwartal:
        msgs.append(kwartal)
    wart = wartosc(c, ceny)
    if st["jednostki_portfela"] > 0:
        cena_j = wart / st["jednostki_portfela"]
        st["szczyt_ceny"] = max(st["szczyt_ceny"], cena_j)
        spadek = cena_j / st["szczyt_ceny"] - 1
        if spadek > -0.01:
            st["alerty"] = []  # back near the peak: the next drop warns again
        for p in c["progi_spadku"]:
            if spadek <= -p and p not in st["alerty"]:
                st["alerty"].append(p)
                ost = p >= max(c["progi_spadku"])
                msgs.append("\n".join([
                    ("⛔" if ost else "⚠️") + " <b>IKE/IKZE: spadek portfela %d%% od szczytu</b>" % round(100 * -spadek), "",
                    "Wartość: %s, wpłacone: %s" % (zl(wart), zl(st["wplaty_zl"])),
                    ("To Twój limit. Nie sprzedawaj w panice: przy dalszych wpłatach plan sam kupuje taniej. "
                     "Jeśli taki spadek jest dla Ciebie za duży, zmniejszmy udział akcji (dziś 25%)."
                     if ost else ("Wczesne ostrzeżenie: do Twojego limitu 10%% zostały ok. %d punkty. Nic nie sprzedawaj; "
                                  "warto już teraz sprawdzić /podzial, czy chcesz mniej akcji." % round(100 * (0.10 + spadek))
                                  if p >= 0.07 else "To jeszcze nie limit (10%). Kolejne wpłaty idą według planu.")),
                    "", CZEKAJ_KRACH,
                    "", "🧯 <b>Twój plan na kryzys</b> (zapisany zawczasu):"] + ["• " + x for x in c["plan_kryzysowy"]] +
                    ["<i>To informacja, nie porada inwestycyjna.</i>"]))
    if st["wplaty_zl"]:   # daily value history for the weekly chart (one point per day, last 3 years)
        h = [x for x in st.get("historia", []) if x[0] != str(dzis)]
        st["historia"] = (h + [[str(dzis), round(wart, 2), st["wplaty_zl"]]])[-800:]
    pit = przypomnienie_pit(c, dzis)
    if pit:
        msgs.append(pit)
    zapisz(c)
    for m in msgs:
        wyslij(m)
    miesiac = dzis.strftime("%Y-%m")
    if (not msgs and dzis.weekday() < 5 and dzis.day <= 7 and st["wplaty_zl"]   # A6: first working day of the month
            and st.get("raport_miesiac") != miesiac):
        c["stan"]["raport_miesiac"] = miesiac
        zapisz(c)
        stan(tytul="📒 <b>IKE/IKZE: raport miesięczny</b>")
        if dzis.month == 1:
            wyslij(przeglad_roku(c, dzis.year - 1))
        if dzis.month in (1, 4, 7, 10):
            wyslij(ranking_etf())
        return
    if not msgs:
        print("IKE: bez wiadomości")


def _liczba(x):
    return float(x.replace(" ", "").replace(",", ".").rstrip("złZŁ"))


def ikze_tekst(c, args=()):
    """/ikze [12|32]: what IKZE would give on top of the plan (tax refund) and its catch, for an employee."""
    try:
        prog = _liczba(args[0]) if args else 12.0
    except ValueError:
        prog = 12.0
    rok = c["kwota_zl"] * 12
    lim = c["limity"].get(str(dt.date.today().year + (1 if dt.date.today().month == 12 else 0)), {}).get("IKZE")
    zwrot = rok * prog / 100

    def f(x):
        return zl(x).replace(",00 zł", " zł")
    return "\n".join([
        "🧾 <b>IKZE obok IKE</b> (przy podatku %s%%)" % pl1(prog),
        "Wpłaty na IKZE odliczasz od dochodu w zeznaniu PIT. %s rocznie (500 zł miesięcznie) to ok. <b>%s zwrotu "
        "podatku</b> co roku, z góry i bez ryzyka. Limit IKZE: %s." % (f(rok), f(zwrot), f(lim) if lim else "?"),
        "",
        "<b>Haczyk:</b>",
        "• Pieniądze są na IKZE do <b>65. roku życia</b>. Wtedy płacisz 10% podatku od całości.",
        "• Wypłata wcześniej: całość doliczana do dochodu i opodatkowana, ulga przepada.",
        "• IKE możesz wypłacić wcześniej (tracisz tylko zwolnienie z podatku od zysku).",
        "",
        "📈 Na długo (6 000 zł rocznie przez 30 lat, 4,4%% rocznie, zwrot z PIT dokładany do IKE): samo IKE ok. 376 tys. zł, "
        "IKZE ok. %s (%s)." % ("381 tys. zł" if prog < 20 else "451 tys. zł", "+1%, przy 12% mało" if prog < 20 else "+20%"),
        "",
        "<b>Dla Twojego planu (ok. 5 lat):</b> zostaw te 500 zł na IKE, bo IKZE zamroziłoby je do 65. roku życia. "
        "IKZE ma sens tylko dla <i>dodatkowych</i> pieniędzy, których na pewno nie ruszysz do emerytury; wtedy zwrot "
        "z PIT warto wpłacać z powrotem na IKZE. Wpłata liczy się do ulgi za rok, w którym dotarła (do 31.12).",
        "Podział (25/35/40) byłby taki sam na obu kontach."])


def pl1(x):
    return ("%g" % x).replace(".", ",")


def poduszka_tekst(c, args=()):
    """/poduszka WYDATKI ODLOZONE: how many months of expenses are set aside outside IKE (kept private)."""
    st = c["stan"]
    if len(args) >= 2:
        try:
            wyd, odl = _liczba(args[0]), _liczba(args[1])
        except ValueError:
            wyd = odl = None
        if wyd and wyd > 0 and odl is not None:
            st["poduszka"] = {"miesiace": round(odl / wyd, 1), "data": dt.date.today().isoformat()}
            zapisz(c)
    p = st.get("poduszka")
    if not p:
        return ("🛟 <b>Poduszka finansowa</b>\nNapisz <code>/poduszka 3000 9000</code>: miesięczne wydatki i ile masz "
                "odłożone poza IKE (konto oszczędnościowe, lokata). Zapiszę tylko liczbę miesięcy, prywatnie.")
    m = p["miesiace"]
    ocena = ("✅ Dobrze: masz zapas na %s mies.. Plan IKE może spokojnie trwać." if m >= 6 else
             "🟡 Masz zapas na %s mies.. Cel to 3–6; dokładaj po trochu poza IKE." if m >= 3 else
             "🔴 Zapas tylko na %s mies.. Najpierw poduszka (3 miesiące wydatków), potem IKE: inaczej jedna "
             "awaria może zmusić Cię do sprzedaży na dołku.")
    return "🛟 <b>Poduszka finansowa</b> (stan z %s)\n%s" % (
        dt.date.fromisoformat(p["data"]).strftime("%d.%m.%Y"), ocena % pl1(m))


def sciaga_pierwsza():
    """The step-by-step guide for the first deposit (PIERWSZA_WPLATA.md) as a Telegram message."""
    import re
    t = open(os.path.join(HERE, "PIERWSZA_WPLATA.md"), encoding="utf-8").read()
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"^# (.+)$", r"📘 <b>\1</b>", t, flags=re.M)
    t = re.sub(r"^## (.+)$", r"\n<b>\1</b>", t, flags=re.M)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def przed_wplata(c, dzis, ceny):
    """1 and 2: the working day before the deposit, a reminder to send the transfer, with a check that every price is
    there; three days before, a silent check that warns only if something is wrong."""
    if dzis < dt.date.fromisoformat(c.get("start", "2000-01-01")) - dt.timedelta(days=5) or not roboczy(dzis):
        return []
    st = c["stan"]
    nast = nastepna_wplata(c, dzis + dt.timedelta(days=1))
    if nast <= dzis:
        return []
    dni_rob = sum(1 for k in range(1, (nast - dzis).days + 1) if roboczy(dzis + dt.timedelta(days=k)))
    brak = [s.split(".")[0] for s in c["podzial"] if not ceny.get(s) or ceny[s] <= 0]
    mies = nast.strftime("%Y-%m")
    kwota = st.get("kwota_jednorazowa", {}).get(mies, c["kwota_zl"])
    out = []
    if dni_rob == 1 and st.get("przypomnienie_przelew") != mies:
        st["przypomnienie_przelew"] = mies
        out.append("📅 <b>Jutro (%s) dzień wpłaty IKE</b>\nZrób dziś przelew %s do XTB, żeby pieniądze były na miejscu. "
                   "Kwoty do kupienia przyślę jutro rano.\n%s" % (
                       nast.strftime("%d.%m"), zl(kwota),
                       "⚠️ Nie mam dziś ceny: %s. Jutro sprawdź ją w XTB przed zakupem." % ", ".join(brak) if brak
                       else "✅ Próba generalna: ceny wszystkich ETF-ów są dostępne."))
    elif dni_rob == 3 and not st.get("wplaty_zl") and not st.get("sciaga_wyslana"):
        st["sciaga_wyslana"] = mies   # before the very first deposit: the step-by-step guide, once
        out.append(sciaga_pierwsza())
    elif dni_rob == 3 and brak and st.get("proba_ostrzezenie") != mies:
        st["proba_ostrzezenie"] = mies
        out.append("⚠️ <b>IKE: próba przed wpłatą %s</b>\nNie mam ceny: %s. Jeśli to się nie zmieni, w dniu wpłaty "
                   "sprawdź cenę w XTB." % (nast.strftime("%d.%m"), ", ".join(brak)))
    return out


def ustaw_kwote(c, args, dzis=None):
    """/kwota 300: a one-off amount for the next deposit; /kwota alone shows the plan; /kwota 500 back to normal."""
    dzis = dzis or dt.date.today()
    mies = nastepna_wplata(c, dzis).strftime("%Y-%m")
    jedn = c["stan"].setdefault("kwota_jednorazowa", {})
    if not args:
        return "✏️ Następna wpłata (%s): %s. Zmień jednorazowo: <code>/kwota 300</code>" % (
            mies, zl(jedn.get(mies, c["kwota_zl"])))
    try:
        kw = float(args[0].replace(",", ".").rstrip("zł"))
    except ValueError:
        return "✏️ Podaj kwotę, np. <code>/kwota 300</code>"
    if not 0 <= kw <= 30000:
        return "✏️ Kwota musi być od 0 do 30 000 zł."
    if kw == c["kwota_zl"]:
        jedn.pop(mies, None)
    else:
        jedn[mies] = kw
    zapisz(c)
    return ("✅ Wpłata za %s: %s (jednorazowo; potem znów %s). Seria wpłat się nie przerywa%s." % (
        mies, zl(kw), zl(c["kwota_zl"]), "" if kw else ", ale przy 0 zł nic nie kupię"))


def historia_csv(c):
    """/historia: deposits and daily values as CSV for a spreadsheet."""
    st = c["stan"]
    L = ["typ;data;kwota_zl;wartosc_zl;wplacone_zl"]
    L += ["wpłata;%s;%s;;" % (m, ("%.2f" % k).replace(".", ",")) for m, k in st.get("wplaty_lista", [])]
    L += ["wartość;%s;;%s;%s" % (d, ("%.2f" % w).replace(".", ","), ("%.2f" % p).replace(".", ","))
          for d, w, p in st.get("historia", [])]
    return "\n".join(L) + "\n"


def podsumowanie_kwartalu(c, dzis, ceny):
    """10: once, at the start of April after the first deposit, a short look back at the first quarter."""
    st = c["stan"]
    start = dt.date.fromisoformat(c.get("start", "2000-01-01"))
    if not (dzis.year == start.year and dzis.month == 4 and roboczy(dzis)) or st.get("kwartal_1") or not st["wplaty_zl"]:
        return None
    st["kwartal_1"] = dzis.isoformat()
    wart = wartosc(c, ceny)
    potw = len([m for m, _ in st.get("wplaty_lista", [])])
    return "\n".join([
        "🗓 <b>IKE: pierwszy kwartał za Tobą</b>", "",
        "Wpłaty: %d, razem %s; wartość dziś %s (%s%s)." % (potw, zl(st["wplaty_zl"]), zl(wart),
                                                        "+" if wart >= st["wplaty_zl"] else "",
                                                        zl(wart - st["wplaty_zl"])),
        "Pytania do siebie: czy zakup zajmował mniej niż 15 minut? Czy spadki mnie stresowały? Czy coś uprościć?",
        "Odpisz, co zmienić, a poprawimy plan. Podział zmieniamy tylko na Twoją decyzję."])


def potwierdz_zakup(c, args):
    """/kupione: confirms this month's purchase; '/kupione VWCE 120 TBSP 180 CASH 200' corrects the amounts (zł)."""
    op = c["stan"].get("ostatni_plan")
    if not op:
        return "✍️ Nie ma jeszcze zakupu do potwierdzenia: pierwszy będzie w dniu wpłaty."
    kody = {s.split(".")[0].replace("ETFB", ""): s for s in op["pozycje"]}
    zmiany = {}
    kursy = {}
    for k, v in zip(args[::2], args[1::2]):
        sym = kody.get(k.upper().replace("ETFB", ""))
        try:
            kw, _, cena = v.partition("@")
            kw = float(kw.replace(",", ".").rstrip("zł"))
            if cena:
                kursy[sym] = float(cena.replace(",", ".").rstrip("zł"))
        except ValueError:
            sym = None
        if not sym:
            return "✍️ Nie rozumiem „%s %s”. Przykład: <code>/kupione VWCE 120 TBSP 180 CASH 200</code>" % (k, v)
        zmiany[sym] = kw
    roznice = []
    for sym, kw in zmiany.items():   # replace the planned amount and units with the real ones
        plan_kw, cena = op["pozycje"][sym]
        prawdziwa = kursy.get(sym, cena)
        c["stan"]["jednostki"][sym] = max(0.0, c["stan"]["jednostki"].get(sym, 0) - plan_kw / cena + kw / prawdziwa)
        op["pozycje"][sym][0] = kw
        if sym in kursy:
            roznice.append("%s: kupione po %s, bot liczył %s (%s)" % (
                sym.split(".")[0], zl(prawdziwa), zl(cena), ("%+.2f%%" % (100 * (prawdziwa / cena - 1))).replace(".", ",")))
    op["kupione"] = True
    zapisz(c)
    return ("✅ Zapisane: zakup z %s potwierdzony%s." % (op["miesiac"], (", kwoty poprawione: " + ", ".join(
        "%s %s" % (s.split(".")[0], zl(k)) for s, k in zmiany.items())) if zmiany else " zgodnie z planem") +
        ("\n🔎 " + "\n🔎 ".join(roznice) if roznice else ""))


def lokata(c, dzis=None):
    """What the same deposits would be worth on a savings account (assumed rate, Belka tax 19% on the interest)."""
    r = c.get("lokata_proc", 4.0) / 100 * 0.81
    dzis = dzis or dt.date.today()
    out = 0.0
    for miesiac, kw in c["stan"].get("wplaty_lista", []):
        y, m = map(int, miesiac.split("-"))
        lat = max(0.0, (dzis - dt.date(y, m, 10)).days / 365.25)
        out += kw * (1 + r) ** lat
    return out


def kalendarz_ics(c, rok):
    """iCalendar file with the deposit days of a year (the first working day from the deposit day on)."""
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//mk86//IKE//PL", "CALSCALE:GREGORIAN"]
    for m in range(1, 13):
        d = dt.date(rok, m, c["dzien_wplaty"])
        while not roboczy(d):
            d += dt.timedelta(days=1)
        if d < dt.date.fromisoformat(c.get("start", "2000-01-01")):
            continue
        L += ["BEGIN:VEVENT", "UID:ike-%s@mk86" % d.isoformat(), "DTSTAMP:%s" % dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
              "DTSTART;VALUE=DATE:%s" % d.strftime("%Y%m%d"),
              "DTEND;VALUE=DATE:%s" % (d + dt.timedelta(days=1)).strftime("%Y%m%d"),
              "SUMMARY:IKE: wpłata %d zł i zakup ETF-ów" % c["kwota_zl"],
              "DESCRIPTION:Kwoty do kupienia przyśle bot w tym dniu. Po zakupie odpisz /kupione.",
              "BEGIN:VALARM", "TRIGGER:PT9H", "ACTION:DISPLAY", "DESCRIPTION:IKE: dziś wpłata", "END:VALARM", "END:VEVENT"]
    return "\r\n".join(L + ["END:VCALENDAR"]) + "\r\n"


def koszty_aktualne():
    """Yearly cost check: TER of VWCE from justETF (stored value 0.14%); None if the page cannot be read."""
    try:
        req = urllib.request.Request("https://www.justetf.com/en/etf-profile.html?isin=IE00BK5BQT80",
                                     headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
        import re
        m = re.search(r"TER[^0-9]{0,200}?(\d+[.,]\d+)\s*%\s*p\.a\.", html)
        return float(m.group(1).replace(",", ".")) if m else None
    except Exception:
        return None


TER = {"VWCE.DE": 0.0014, "ETFBTBSP.WA": 0.0060, "ETFBCASH.WA": 0.0037, "XEON.DE": 0.0010}   # yearly fund fees (VWCE: justETF 21.12.2026; ETFBCASH: KID via XTB 25.12.2026)


def koszty_tekst(c, wart):
    """4.4: costs paid so far, in złoty: currency conversion at purchases plus the funds' yearly fees (estimate)."""
    st = c["stan"]
    lat = len(st.get("wplaty_lista", [])) / 12
    ter = sum(wart * c["podzial"][s] * TER.get(s, 0.002) for s in c["podzial"]) * lat / 2   # average balance ≈ half
    return "💸 Koszty do dziś: przewalutowanie ok. %s, opłaty funduszy ok. %s (szacunek)" % (
        zl(st.get("koszty_fx_zl", 0.0)), zl(ter))


def odchylenie_podzialu(c, ceny):
    """4.2: how far the holdings are from the target split, and how many deposits close the gap without selling."""
    st = c["stan"]
    wart = wartosc(c, ceny)
    if not wart:
        return None
    teraz = {s: st["jednostki"].get(s, 0) * ceny[s] / wart for s in c["podzial"]}
    naj = max(c["podzial"], key=lambda s: abs(teraz[s] - c["podzial"][s]))
    odch = teraz[naj] - c["podzial"][naj]
    brak = sum(max(0.0, c["podzial"][s] * wart - teraz[s] * wart) for s in c["podzial"])
    n = int(-(-brak // c["kwota_zl"])) if brak > 1 else 0
    return "⚖️ Podział: największe odchylenie %s %s pkt od celu; wyrównanie samymi wpłatami: %s" % (
        naj.split(".")[0], ("%+.1f" % (100 * odch)).replace(".", ","),
        "nie trzeba" if n == 0 else "ok. %d wpłat(y), bez sprzedaży" % n)


def porownaj_xtb(c, args):
    """4.3: /xtb VWCE 0,1657 TBSP 0,7584 CASH 1,3425 – units from the XTB account against the bot's record."""
    if not args or len(args) % 2:
        return ("🔁 Wpisz liczbę jednostek z XTB, np. <code>/xtb VWCE 0,1657 TBSP 0,7584 CASH 1,3425</code>. "
                "Porównam ze stanem w bocie i poprawię go na Twoje dane.")
    kody = {s.split(".")[0].replace("ETFB", ""): s for s in c["podzial"]}
    L = ["🔁 <b>Porównanie z XTB</b>"]
    for k, v in zip(args[::2], args[1::2]):
        sym = kody.get(k.upper().replace("ETFB", ""))
        try:
            j = float(v.replace(",", "."))
        except ValueError:
            sym = None
        if not sym:
            return "🔁 Nie rozumiem „%s %s”." % (k, v)
        bot = c["stan"]["jednostki"].get(sym, 0)
        L.append("%s: XTB %s, bot %s %s" % (k.upper(), ("%.4f" % j).replace(".", ","), ("%.4f" % bot).replace(".", ","),
                                            "✅" if abs(j - bot) < 1e-4 else "→ poprawione na dane z XTB"))
        c["stan"]["jednostki"][sym] = j
    zapisz(c)
    return "\n".join(L)


def alarm_rynku(c, ceny, dzis):
    """4.5: when world stocks (VWCE) fall 20% from their peak, one calm message: the plan now buys cheaper."""
    st = c["stan"]
    p = ceny.get("VWCE.DE")
    if not p or not st["wplaty_zl"]:
        return None
    st["szczyt_vwce"] = max(st.get("szczyt_vwce", p), p)
    spadek = p / st["szczyt_vwce"] - 1
    if spadek > -0.10:
        st.pop("alarm_vwce", None)
    if spadek <= -0.20 and not st.get("alarm_vwce"):
        st["alarm_vwce"] = dzis.isoformat()
        return ("🌍 <b>Akcje świata (VWCE) −%d%% od szczytu</b>\nTo rzadka okazja w długim planie: każda wpłata kupuje "
                "teraz akcje taniej. Podziału nie zmieniamy, nic nie sprzedajemy; kolejne wpłaty zrobią swoje.\n"
                "<i>To informacja, nie porada inwestycyjna.</i>" % round(-100 * spadek))
    return None


ETF_LISTA = {"VWCE (FTSE All-World)": "IE00BK5BQT80", "FWRA (FTSE All-World, nowszy)": "IE000716YHJ7",
             "SPYY (MSCI ACWI)": "IE00B3YLTY66", "IWDA (MSCI World, bez rynków wschodzących)": "IE00B4L5Y983"}


def ter_isin(isin):
    try:
        req = urllib.request.Request("https://www.justetf.com/en/etf-profile.html?isin=" + isin,
                                     headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
        import re
        m = re.search(r"TER[^0-9]{0,200}?(\d+[.,]\d+)\s*%\s*p\.a\.", html)
        return float(m.group(1).replace(",", ".")) if m else None
    except Exception:
        return None


def ranking_etf():
    """4.9: every quarter, the yearly fee of world-equity ETFs available in XTB (justETF)."""
    wyn = sorted(((ter_isin(i), n) for n, i in ETF_LISTA.items()), key=lambda x: (x[0] is None, x[0] or 9))
    L = ["🏷 <b>Ranking tanich ETF-ów na akcje świata</b> (opłata roczna, justETF)"]
    for t, n in wyn:
        L.append("• %s: %s" % (n, ("%.2f%%" % t).replace(".", ",") if t is not None else "nie udało się sprawdzić"))
    L.append("Różnica 0,1 pkt to ok. 30 zł rocznie na 30 000 zł. Zmiana funduszu tylko Twoją decyzją; nie sprzedawaj "
             "VWCE z tego powodu, nowy fundusz można co najwyżej dokupować.")
    return "\n".join(L)


def przeglad_roku(c, rok):
    """January: one report on the past year – result, deposits, conversion cost, inflation, does the split still fit."""
    st = c["stan"]; h = st.get("historia", [])
    w_roku = [x for x in h if x[0].startswith(str(rok))]
    L = ["🗓 <b>IKE/IKZE: przegląd roku %d</b>" % rok, ""]
    if not w_roku:
        return "\n".join(L + ["Brak danych z tego roku."])
    przed = [x for x in h if x[0] < "%d-01-01" % rok]
    p0 = przed[-1] if przed else [None, 0.0, 0.0]
    k = w_roku[-1]
    wplaty = k[2] - p0[2]
    zysk = k[1] - p0[1] - wplaty
    euro = sum(w for s, w in c["podzial"].items() if not s.endswith(".WA"))
    L += ["Wpłacone w roku: %s; wartość na koniec: %s; wynik inwestycji w roku: %s" % (zl(wplaty), zl(k[1]),
          ("+" if zysk >= 0 else "") + zl(zysk)),
          "💱 Przewalutowanie przy zakupach (0,5%% na ETF-ach w euro): ok. %s" % zl(wplaty * euro * 0.005)]
    i = inflacja_rr()
    if i:
        L.append("🧺 Inflacja (ostatni miesiąc %s): %s rok do roku" % (i[0], ("%.1f%%" % (100 * i[1])).replace(".", ",")))
        nowa = round(c["kwota_zl"] * (1 + max(i[1], 0)) / 10) * 10
        if nowa > c["kwota_zl"]:
            L.append("💡 Propozycja: podnieś wpłatę o inflację z %s do %s, żeby realnie odkładać tyle samo. "
                     "Decyzja jest Twoja: odpisz, jeśli chcesz zmienić stałą kwotę." % (zl(c["kwota_zl"]), zl(nowa)))
    ter = koszty_aktualne()
    L.append("🔎 Koszty: opłata VWCE (TER) %s; przewalutowanie XTB było 0,5%% – sprawdź tabelę opłat XTB, czy się nie "
             "zmieniło." % (("%.2f%%" % ter).replace(".", ",") + (" – <b>zmiana!</b> (było 0,14%)" if abs(ter - 0.14) > 0.005 else
                                                                   " (bez zmian)") if ter else "nie udało się sprawdzić (było 0,14%)"))
    try:
        od = odchylenie_podzialu(c, ceny_pln(c["podzial"]))
        if od:
            L.append(od)
    except Exception:
        pass
    L += ["", "❓ Czy podział nadal pasuje? Spadek, który zniesiesz, i cel się nie zmieniły? Sprawdź /podzial, np. "
          "<code>/podzial 20 80</code>. Zmiana podziału tylko Twoją decyzją.",
          "<i>To informacja, nie porada inwestycyjna.</i>"]
    return "\n".join(L)


def przypomnienie_pit(c, dzis):
    """Once a year in February: IKZE deposits lower the tax; the refund can go into the plan."""
    st = c["stan"]; rok = str(dzis.year - 1)
    if dzis.month != 2 or dzis.day < 10 or dzis.weekday() > 4 or st.get("pit_rok") == rok or not st["wplaty_rok"].get(rok):
        return None
    st["pit_rok"] = rok
    w = st["wplaty_rok"][rok]
    return ("🧾 <b>PIT za %s</b>\n\nJeśli część wpłat (razem w planie: %s) szła na <b>IKZE</b>, odlicz ją w PIT "
            "(załącznik PIT/O; XTB przysyła zaświadczenie o wpłatach). Na etacie zwrot to 12%% odliczonej kwoty, w progu "
            "32%% więcej, np. przy 6 000 zł wpłat na IKZE ok. 720 zł. Zwrot możesz dołożyć do planu jako dodatkową wpłatę.\n"
            "Wpłaty na IKE nie dają ulgi w PIT. Termin rozliczenia: 30 kwietnia.\n<i>To informacja, nie porada podatkowa.</i>"
            % (rok, zl(w)))


def stan(tytul="📒 <b>IKE/IKZE: stan portfela</b>"):
    c = wczytaj()
    st = c["stan"]
    ceny = ceny_pln(c["podzial"])
    wart = wartosc(c, ceny)
    L = [tytul, ""]
    if st["wplaty_zl"] and st["jednostki_portfela"]:
        spad = 1 - (wart / st["jednostki_portfela"]) / st["szczyt_ceny"] if st["szczyt_ceny"] else 0
        L = [("🟢" if spad < 0.05 else "🟡" if spad < 0.10 else "🔴") + " " + tytul, ""]
    if not st["wplaty_zl"]:
        L.append("Jeszcze bez wpłat. Pierwsze przypomnienie przyjdzie %d. dnia miesiąca." % c["dzien_wplaty"])
    else:
        cena_j = wart / st["jednostki_portfela"]
        L += ["Wartość: %s, wpłacone: %s, wynik: %s (%s)" % (
                  zl(wart), zl(st["wplaty_zl"]), zl(wart - st["wplaty_zl"]),
                  ("%+.1f%%" % (100 * (wart / st["wplaty_zl"] - 1))).replace(".", ",")),
              "Spadek od szczytu: %s (limit 10%%)" % ("%.1f%%" % (100 * (1 - cena_j / st["szczyt_ceny"]))).replace(".", ","),
              podatek_ike(wart, st["wplaty_zl"]), postep(c)]
        lk = lokata(c)
        if lk:
            L.append("🏦 Te same wpłaty na lokacie %s%% (po podatku): %s → plan %s o %s" % (
                ("%g" % c.get("lokata_proc", 4.0)).replace(".", ","), zl(lk), "lepszy" if wart >= lk else "gorszy",
                zl(abs(wart - lk))))
        zw = z_waluty(c, ceny)
        if zw is not None and abs(zw) >= 1:
            L.append("💶 Z tego sam kurs walut (euro/dolar wobec złotego): %s – to nie zasługa ani wina planu" % (
                ("+" if zw >= 0 else "") + zl(zw)))
        r = realnie(wart, st.get("wplaty_lista", []), hicp_pl())
        if r:
            L.append("🧺 Po inflacji (ceny do %s): %s" % (r[1], ("+" if r[0] >= 0 else "") + zl(r[0])))
        (lo, mid, hi), zostalo = prognoza(wart, st["wplaty_zl"], c["kwota_zl"])
        if zostalo:
            L.append("🔭 Prognoza na koniec planu (za %d mies.): ok. %s (słabo %s, dobrze %s)" % (
                zostalo, zl(mid).replace(",00", ""), zl(lo).split(",")[0] + " zł", zl(hi).split(",")[0] + " zł"))
        L.append(koszty_tekst(c, wart))
        L.append("")
        for s, w in c["podzial"].items():
            v = st["jednostki"].get(s, 0) * ceny[s]
            L.append("%s: %s (%.0f%%, cel %.0f%%)" % (s.split(".")[0], zl(v), 100 * v / wart if wart else 0, 100 * w))
    L.append("<i>Model portfela: zakłada zakupy z przypomnień. To informacja, nie porada inwestycyjna.</i>")
    zapisz(c)
    wyslij("\n".join(L))


def podatek_ike(wart, wplaty):
    """IKE: no tax inside the account; withdrawing before 60 (55 with pension rights) pays 19% on the gain."""
    zysk = wart - wplaty
    if zysk <= 0:
        return "🧾 Podatek Belki: 0 zł (brak zysku). W IKE sprzedaż i przestawianie ETF-ów są bez podatku."
    return ("🧾 W IKE przy wypłacie po 60. roku życia: 0 zł podatku. Przy wcześniejszej wypłacie: 19%% od zysku, ok. %s, zostaje %s" % (
        zl(0.19 * zysk), zl(wart - 0.19 * zysk)))


def prognoza(wart, wplaty, kwota, miesiecy_razem=60):
    """Value at the end of the 5-year plan at +3.0%, +5.5% and +8.0% a year, with the remaining monthly deposits: the 10th,
    50th and 90th percentile of 5 000 bootstrapped 5-year paths of the 25/35/40 plan with ETFBCASH, real NBP rates
    (godzina/WYNIKI.md, 25.12.2026)."""
    zostalo = max(0, miesiecy_razem - int(round(wplaty / kwota)))
    out = []
    for r in (0.030, 0.055, 0.080):
        m = (1 + r) ** (1 / 12) - 1
        v = wart
        for _ in range(zostalo):
            v = v * (1 + m) + kwota
        out.append(v)
    return out, zostalo


_HICP = {}


def hicp_pl():
    """Polish consumer price index by month from Eurostat (HICP, 2015=100): {'2026-10': 135.2, ...}; {} if unreachable."""
    if not _HICP:
        base = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_midx"
        # Eurostat rebased the HICP (2015=100 ended with 2025); take whichever base has the latest month.
        best = {}
        # Since 2026 Eurostat publishes the HICP in prc_hicp_minr with the COICOP 2018 codes (TOTAL); the old
        # prc_hicp_midx stopped at 2025-12. Try the new set first (2015=100 keeps continuity with older months).
        for unit in ("I15", "I25"):
            try:
                with urllib.request.urlopen(urllib.request.Request(
                        base.replace("prc_hicp_midx", "prc_hicp_minr") + "?format=JSON&lang=EN&geo=PL&coicop18=TOTAL"
                        "&unit=%s" % unit, headers={"User-Agent": "mk86-bot", "Accept": "application/json"}),
                        timeout=30) as r:
                    h = parse_hicp(json.loads(r.read()))
                if h and (not best or max(h) > max(best)):
                    best = h
            except Exception as e:
                HICP_BLAD[:] = ["minr %s %s: %s" % (unit, type(e).__name__, str(e)[:120])]
        for unit in ("I25", "I15"):
            for q in ("?format=JSON&lang=EN&geo=PL&coicop=CP00&unit=%s&lastTimePeriod=48" % unit,
                      "?format=JSON&lang=EN&geo=PL&coicop=CP00&unit=%s" % unit):
                try:
                    with urllib.request.urlopen(urllib.request.Request(base + q, headers={"User-Agent": "mk86-bot",
                                                "Accept": "application/json"}), timeout=30) as r:
                        h = parse_hicp(json.loads(r.read()))
                    if h and (not best or max(h) > max(best)):
                        best = h
                    if h:
                        break
                except Exception as e:
                    HICP_BLAD[:] = ["%s %s: %s" % (unit, type(e).__name__, str(e)[:120])]
        if best:   # extend a stale index with the monthly rates, which do not depend on the base year
            try:
                with urllib.request.urlopen(urllib.request.Request(
                        base.replace("prc_hicp_midx", "prc_hicp_mmor") + "?format=JSON&lang=EN&geo=PL&coicop=CP00"
                        "&unit=RCH_M&lastTimePeriod=24", headers={"User-Agent": "mk86-bot", "Accept": "application/json"}),
                        timeout=30) as r:
                    best = przedluz(best, parse_hicp(json.loads(r.read())))
            except Exception as e:
                HICP_BLAD[:] = ["RCH_M %s: %s" % (type(e).__name__, str(e)[:120])]
        _HICP.update(best or gus_indeks())
    return _HICP


def gus_indeks():
    """Fallback when Eurostat is unreachable: a monthly index from GUS yearly CPI (dane/inflacja_pl_gus.json), spread evenly."""
    try:
        rok = json.load(open(os.path.join(HERE, "dane", "inflacja_pl_gus.json")))["rok"]
    except Exception:
        return {}
    out, v = {}, 100.0
    for y in sorted(rok, key=int):
        for m in range(1, 13):
            v *= (rok[y] / 100) ** (1 / 12)
            out["%s-%02d" % (y, m)] = v
    return out


def przedluz(indeks, mies_zmiany):
    """Index {month: value} extended forward with monthly % changes {month: 0.4, ...} for the months it lacks."""
    out = dict(indeks)
    for m in sorted(mies_zmiany):
        if m > max(out):
            y, mm = map(int, m.split("-"))
            prev = "%d-%02d" % (y - (mm == 1), 12 if mm == 1 else mm - 1)
            if prev not in out:
                break
            out[m] = out[prev] * (1 + mies_zmiany[m] / 100)
    return out


def inflacja_rr(h=None):
    """(month, consumer prices year on year) from the latest HICP month; None without data."""
    h = h if h is not None else hicp_pl()
    if not h:
        return None
    m = max(h); y, mm = m.split("-"); prev = "%d-%s" % (int(y) - 1, mm)
    return (m, h[m] / h[prev] - 1) if prev in h else None


HICP_BLAD = []


def parse_hicp(js):
    idx = js["dimension"]["time"]["category"]["index"]
    out = {}
    for per, pos in idx.items():
        v = js["value"].get(str(pos))
        if v is not None:
            out[per.replace("M", "-")] = float(v)
    return out


def realnie(wart, wplaty_lista, h):
    """Gain after inflation: value minus each deposit grown with prices since its month. None without data."""
    if not h or not wplaty_lista:
        return None
    last = h[max(h)]
    base = 0.0
    for miesiac, kw in wplaty_lista:
        ref = h.get(miesiac) or h[min(h, key=lambda k: abs(int(k[:4]) * 12 + int(k[5:]) - int(miesiac[:4]) * 12 - int(miesiac[5:])))]
        base += kw * last / ref
    return wart - base, max(h)


def kupione(sym, jednostki):
    """Poprawka: ustaw liczbę jednostek ETF-u, którą naprawdę masz."""
    c = wczytaj()
    ceny = ceny_pln(c["podzial"])
    st = c["stan"]
    stara = wartosc(c, ceny)
    st["jednostki"][sym] = float(jednostki)
    if st["jednostki_portfela"]:  # keep the fund-style price unchanged by the correction
        st["jednostki_portfela"] *= wartosc(c, ceny) / stara if stara else 1
    zapisz(c)
    print("ustawiono %s" % sym)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "dzien":
        dzien()
    elif cmd == "stan":
        stan()
    elif cmd == "kupione" and len(sys.argv) == 4:
        kupione(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
        sys.exit(2)
