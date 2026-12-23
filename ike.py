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
    "kwota_zl": 500,
    # 25% akcje świata, 75% bezpieczna część rozłożona na polskie obligacje skarbowe i euro-gotówkę:
    # sam ETFBTBSP spadł w 2022 o 14,5%, a w mieszance 25/75 dałby −12,8%, czyli ponad limit 10%.
    "podzial": {"VWCE.DE": 0.25, "ETFBTBSP.WA": 0.35, "XEON.DE": 0.40},
    "nazwy": {"VWCE.DE": "Vanguard FTSE All-World (akcje całego świata)",
              "ETFBTBSP.WA": "Beta ETF Obligacji Skarbowych (polskie obligacje)",
              "XEON.DE": "Xtrackers EUR Overnight (euro-gotówka)"},
    "progi_spadku": [0.05, 0.10],
    # roczne limity wpłat (obwieszczenia MRPiPS): IKE, IKZE dla osób bez działalności
    "limity": {"2026": {"IKE": 28260, "IKZE": 11304}, "2027": {"IKE": 30099, "IKZE": 12039.60}},
    "stan": {"jednostki": {}, "wplaty_zl": 0.0, "jednostki_portfela": 0.0, "szczyt_ceny": 0.0,
             "ostatnia_wplata": None, "alerty": [], "wplaty_rok": {}, "raport_miesiac": None},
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
    return out


def zl(x):
    return "{:,.2f} zł".format(x).replace(",", " ").replace(".", ",")


def wartosc(c, ceny):
    return sum(j * ceny[s] for s, j in c["stan"]["jednostki"].items())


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
    return (dzis.weekday() < 5 and dzis.day >= c["dzien_wplaty"]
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
            st["jednostki"][s] = st["jednostki"].get(s, 0) + j
            L.append("🔵 <b>%s</b> (%s): %s ≈ %s jedn. po %s" % (
                notify.esc(c["nazwy"].get(s, s)), notify.esc(s.split(".")[0]), zl(kw),
                ("%.4f" % j).replace(".", ","), zl(ceny[s])))
        st["jednostki_portfela"] += c["kwota_zl"] / cena_j
        st["wplaty_zl"] += c["kwota_zl"]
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
                     if ost else "To jeszcze nie limit (10%). Kolejne wpłaty idą według planu."),
                    "<i>To informacja, nie porada inwestycyjna.</i>"]))
    zapisz(c)
    for m in msgs:
        wyslij(m)
    miesiac = dzis.strftime("%Y-%m")
    if (not msgs and dzis.weekday() < 5 and dzis.day <= 7 and st["wplaty_zl"]   # A6: first working day of the month
            and st.get("raport_miesiac") != miesiac):
        c["stan"]["raport_miesiac"] = miesiac
        zapisz(c)
        stan(tytul="📒 <b>IKE/IKZE: raport miesięczny</b>")
        return
    if not msgs:
        print("IKE: bez wiadomości, wartość %s" % zl(wart))


def stan(tytul="📒 <b>IKE/IKZE: stan portfela</b>"):
    c = wczytaj()
    st = c["stan"]
    ceny = ceny_pln(c["podzial"])
    wart = wartosc(c, ceny)
    L = [tytul, ""]
    if not st["wplaty_zl"]:
        L.append("Jeszcze bez wpłat. Pierwsze przypomnienie przyjdzie %d. dnia miesiąca." % c["dzien_wplaty"])
    else:
        cena_j = wart / st["jednostki_portfela"]
        L += ["Wartość: %s, wpłacone: %s, wynik: %s (%s)" % (
                  zl(wart), zl(st["wplaty_zl"]), zl(wart - st["wplaty_zl"]),
                  ("%+.1f%%" % (100 * (wart / st["wplaty_zl"] - 1))).replace(".", ",")),
              "Spadek od szczytu: %s (limit 10%%)" % ("%.1f%%" % (100 * (1 - cena_j / st["szczyt_ceny"]))).replace(".", ","),
              podatek_ike(wart, st["wplaty_zl"]), ""]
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
