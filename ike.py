#!/usr/bin/env python3
"""Asystent planu IKE/IKZE: przypomnienie w dniu wpłaty, podział na ETF-y, ostrzeżenie przy spadku.

  python3 ike.py dzien    codziennie: w dniu wpłaty (albo pierwszym dniu roboczym po nim) wysyła, co kupić;
                          zawsze sprawdza spadek portfela od szczytu i ostrzega przy 5% i przy 10%
  python3 ike.py stan     wysyła stan portfela: wartość, wpłaty, zysk, spadek od szczytu, podział
  python3 ike.py kupione SYMBOL JEDNOSTKI   poprawka, gdy kupiłeś inaczej niż w przypomnieniu

Ustawienia i stan: paper/ike.json. Bot nie składa zleceń: zakłada, że kupiłeś to, co podpowiedział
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
PLIK = os.path.join(HERE, "paper", "ike.json")
DOMYSLNE = {
    "dzien_wplaty": 10,
    "start": "2027-01-01",   # pierwsza wpłata w styczniu 2027 (wcześniej żadnych przypomnień)
    "kwota_zl": 500,
    # 25% akcje świata, 75% bezpieczna część rozłożona na polskie obligacje skarbowe i euro-gotówkę:
    # sam ETFBTBSP spadł w 2022 o 14,5%, a w mieszance 25/75 dałby −12,8%, czyli ponad limit 10%.
    "podzial": {"VWCE.DE": 0.25, "ETFBTBSP.WA": 0.35, "XEON.DE": 0.40},
    "nazwy": {"VWCE.DE": "Vanguard FTSE All-World (akcje całego świata)",
              "ETFBTBSP.WA": "Beta ETF Obligacji Skarbowych (polskie obligacje)",
              "XEON.DE": "Xtrackers EUR Overnight (euro-gotówka)"},
    "progi_spadku": [0.05, 0.07, 0.10],   # 7%: early warning before the 10% limit
    # roczne limity wpłat (obwieszczenia MRPiPS): IKE, IKZE dla osób bez działalności
    "limity": {"2026": {"IKE": 28260, "IKZE": 11304}, "2027": {"IKE": 30099, "IKZE": 12039.60}},
    "stan": {"jednostki": {}, "wplaty_zl": 0.0, "jednostki_portfela": 0.0, "szczyt_ceny": 0.0,
             "ostatnia_wplata": None, "alerty": [], "wplaty_rok": {}, "raport_miesiac": None,
             "seria": 0, "kamienie": []},
    "cel_zl": 30000,   # 500 zł × 12 miesięcy × 5 lat
    "kamienie_zl": [1000, 5000, 10000, 20000, 30000],
}


def _uzupelnij(c):
    """Older ike.json files lack the newer keys."""
    d = json.loads(json.dumps(DOMYSLNE))
    for k, v in d.items():
        c.setdefault(k, v)
    for k, v in d["stan"].items():
        c["stan"].setdefault(k, v)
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


def nastepna_wplata(c, dzis):
    """The next deposit reminder date (the deposit day, moved to Monday at a weekend)."""
    dzis = max(dzis, dt.date.fromisoformat(c.get("start", "2000-01-01")))
    y, m = dzis.year, dzis.month
    if c["stan"]["ostatnia_wplata"] == dzis.strftime("%Y-%m") or dzis.day > c["dzien_wplaty"]:
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    d = dt.date(y, m, c["dzien_wplaty"])
    while d.weekday() >= 5:
        d += dt.timedelta(days=1)
    return d


def krotko(dzis=None):
    """One line for the daily summary: 'nothing to do today' with progress, or 'today is the deposit day'."""
    dzis = dzis or dt.date.today()
    c = wczytaj()
    if czy_dzien_wplaty(c, dzis):
        return "💰 <b>IKE/IKZE: dziś dzień wpłaty</b> – szczegóły w osobnej wiadomości"
    return "✅ IKE/IKZE: dziś nic nie musisz robić. Następna wpłata %s\n%s" % (
        nastepna_wplata(c, dzis).strftime("%d.%m.%Y"), postep(c))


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
    return (dzis >= dt.date.fromisoformat(c.get("start", "2000-01-01")) and dzis.weekday() < 5 and dzis.day >= c["dzien_wplaty"]
            and c["stan"]["ostatnia_wplata"] != dzis.strftime("%Y-%m"))


def wyslij(tekst):
    try:
        print("[%s]\n%s" % (notify.send(tekst, html=True), tekst))
    except RuntimeError as e:
        print("[nie wysłano] %s\n%s" % (e, tekst))
        raise SystemExit(1)


def dzien(dzis=None):
    dzis = dzis or dt.date.today()
    c = wczytaj()
    st = c["stan"]
    ceny = ceny_pln(c["podzial"])
    msgs = []
    if czy_dzien_wplaty(c, dzis):
        plan = plan_zakupu(c, ceny)
        wart0 = wartosc(c, ceny)
        cena_j = wart0 / st["jednostki_portfela"] if st["jednostki_portfela"] else 1.0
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
              "Jeśli kupisz inaczej, napisz mi, a poprawię stan.</i>"]
        msgs.append("\n".join(L))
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
                    "<i>To informacja, nie porada inwestycyjna.</i>"]))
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
        return
    if not msgs:
        print("IKE: bez wiadomości, wartość %s" % zl(wart))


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
    """Value at the end of the 5-year plan at +3.4%, +5.0% and +6.5% a year (the range from ike_historia/WYNIKI.md),
    with the remaining monthly deposits."""
    zostalo = max(0, miesiecy_razem - int(round(wplaty / kwota)))
    out = []
    for r in (0.034, 0.05, 0.065):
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
        _HICP.update(best)
    return _HICP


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
    print("ustawiono %s = %s jedn." % (sym, jednostki))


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
