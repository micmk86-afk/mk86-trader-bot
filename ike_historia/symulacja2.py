"""Symulacja planu na 5 lat z prawdziwą inflacją dla EDO (pomysły 2, 4, 7; 24.12.2026).

- EDO według serii EDO1236: 5,35% w pierwszym roku każdej transzy, potem inflacja + 2,00% (ujemna liczona jako 0),
  kapitalizacja co rok; wcześniejszy wykup po 5 latach: 3 zł od obligacji 100 zł (najwyżej narosłe odsetki).
  Inflacja: HICP Polska r/r (Eurostat, ike_historia/inflacja_pl.json; bliska CPI GUS) z miesiąca przed bieżącym.
- Wpłata 500 zł co 21 sesji idzie tylko w części poniżej docelowego udziału (bez sprzedaży).
- Przewalutowanie XTB 0,5% przy kupnie i przy sprzedaży ETF-ów w euro (VWCE, XEON).
- Losowane 63-dniowe kawałki historii 2008–2025 (akcje i inflacja z tych samych dni).
python3 ike_historia/symulacja2.py → ike_historia/symulacja2.txt
"""
import datetime as dt, importlib.util, json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ike_t", os.path.join(HERE, "test.py"))
t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
DNI, BLOK, SCIEZEK, WPLATA, FX = 1260, 63, 2000, 500.0, 0.005
EDO1, MARZA, OPLATA = 0.0535, 0.02, 0.03
EURO = {"VWCE", "XEON"}


def inflacja():
    rr = json.load(open(os.path.join(HERE, "inflacja_pl.json")))["rr"]
    return {m: v / 100 for m, v in rr.items()}


def dane():
    acwi, xeon, ief, usd, eur = t.hist("ACWI"), t.hist("XEON.DE"), t.hist("IEF"), t.hist("PLN=X"), t.hist("EURPLN=X")
    inf = inflacja()
    start = max(min(acwi), min(xeon), min(usd), min(eur))
    koniec = dt.date.fromisoformat(max(inf) + "-28")
    days = sorted(d for d in set(acwi) | set(xeon) | set(eur) if start <= d <= koniec and d.weekday() < 5)
    A, X, I, U, R = (t.ffill(s, days) for s in (acwi, xeon, ief, usd, eur))
    rows = []
    for a, b in zip(days, days[1:]):
        m = (b.replace(day=1) - dt.timedelta(days=1)).strftime("%Y-%m")   # CPI known in the month before
        rows.append({"d": b, "VWCE": A[b] * U[b] / (A[a] * U[a]) - 1, "TBSP": I[b] / I[a] - 1,
                     "XEON": X[b] * R[b] / (X[a] * R[a]) - 1, "inf": inf.get(m, 0.0)})
    return rows


def przebieg(path, w):
    """One 5-year path. Returns (worst fall of the time-weighted value, final value after costs, deposits)."""
    hold = {k: 0.0 for k in w if k != "EDO"}
    mlode, stare, edo_nom = [], 0.0, 0.0   # EDO tranches in their first year [value, days], older value, nominal
    nav = peak = 1.0; dd = 0.0; wpl = 0.0
    for i, r in enumerate(path):
        v0 = sum(hold.values()) + sum(x[0] for x in mlode) + stare
        for k in hold:
            hold[k] *= 1 + r[k]
        for x in mlode:
            x[0] *= 1 + EDO1 / 252; x[1] += 1
        stare *= 1 + (max(r["inf"], 0) + MARZA) / 252
        while mlode and mlode[0][1] >= 252:
            stare += mlode.pop(0)[0]
        v1 = sum(hold.values()) + sum(x[0] for x in mlode) + stare
        if v0 > 0:
            nav *= v1 / v0; peak = max(peak, nav); dd = min(dd, nav / peak - 1)
        if i % 21 == 0:   # deposit, topping up what is below its target share
            teraz = dict(hold); teraz["EDO"] = sum(x[0] for x in mlode) + stare
            cel = {k: (v1 + WPLATA) * w[k] for k in w}
            brak = {k: max(0.0, cel[k] - teraz.get(k, 0)) for k in w}
            s = sum(brak.values()) or 1
            for k in w:
                kw = WPLATA * (brak[k] / s if sum(brak.values()) else w[k])
                if k == "EDO":
                    mlode.append([kw, 0]); edo_nom += kw
                else:
                    hold[k] += kw * (1 - FX if k in EURO else 1)
            wpl += WPLATA
    edo_wart = sum(x[0] for x in mlode) + stare
    oplata = min(OPLATA * edo_nom, max(0.0, edo_wart - edo_nom))
    koniec = sum(v * (1 - FX if k in EURO else 1) for k, v in hold.items()) + edo_wart - oplata
    return dd, koniec, wpl


def symuluj(rows, w, seed=3):
    rnd = random.Random(seed); wyn = []
    for _ in range(SCIEZEK):
        path = []
        while len(path) < DNI:
            s = rnd.randrange(0, len(rows) - BLOK); path += rows[s:s + BLOK]
        wyn.append(przebieg(path[:DNI], w))
    konce = sorted(k for _, k, _ in wyn)
    return {"nad10": sum(dd < -0.10 for dd, _, _ in wyn) / len(wyn), "mediana": konce[len(konce) // 2],
            "zly": konce[len(konce) // 10], "dobry": konce[9 * len(konce) // 10], "wplaty": wyn[0][2]}


def kryzys(rows, w, od, do, kwota=30000.0):
    """Loss in zł of an account already holding `kwota` in the target split during a historical crisis."""
    hold = {k: kwota * x for k, x in w.items()}
    low = kwota; v = kwota
    for r in rows:
        if not od <= r["d"] <= do:
            continue
        for k in hold:
            hold[k] *= 1 + ((max(r["inf"], 0) + MARZA) / 252 if k == "EDO" else r[k])
        v = sum(hold.values()); low = min(low, v)
    return low - kwota, v - kwota


PORTFELE = [("25/35/40 (obecny; TBSP bez waluty, XEON w euro)", {"VWCE": .25, "TBSP": .35, "XEON": .40}),
            ("20 VWCE / 80 EDO", {"VWCE": .20, "EDO": .80}),
            ("25 VWCE / 75 EDO", {"VWCE": .25, "EDO": .75}),
            ("30 VWCE / 70 EDO", {"VWCE": .30, "EDO": .70})]
KRYZYSY = [("krach 2008–2009", dt.date(2008, 9, 1), dt.date(2009, 3, 9)),
           ("covid 2020", dt.date(2020, 2, 19), dt.date(2020, 3, 23)),
           ("rok 2022 (inflacja, stopy)", dt.date(2022, 1, 3), dt.date(2022, 12, 30))]


def main():
    rows = dane()
    zl = lambda x: ("%.0f zł" % x).replace("-", "−")
    L = ["Historia %s – %s, %d ścieżek po 5 lat, 500 zł co miesiąc (30 000 zł). Wynik po przewalutowaniu i "
         "opłacie za wcześniejszy wykup EDO." % (rows[0]["d"], rows[-1]["d"], SCIEZEK), ""]
    for nazwa, w in PORTFELE:
        s = symuluj(rows, w)
        L.append("%s: spadek > 10%%: %.0f%%; na koniec mediana %s, zły 1 na 10 %s, dobry 1 na 10 %s" % (
            nazwa, 100 * s["nad10"], zl(s["mediana"]), zl(s["zly"]), zl(s["dobry"])))
    L += ["", "Kryzysy: konto z 30 000 zł w danym podziale (najgłębszy moment / na koniec okresu):"]
    for nazwa, w in PORTFELE:
        L.append("%s: %s" % (nazwa, "; ".join("%s %s / %s" % ((k,) + tuple(zl(x) for x in kryzys(rows, w, a, b)))
                                              for k, a, b in KRYZYSY)))
    L += ["", "EDO kupuje się na IKE tylko przez IKE-Obligacje w PKO BP; jedna osoba może mieć jedno IKE i jedno IKZE.",
          "Historia nie gwarantuje przyszłości; HICP jest przybliżeniem inflacji GUS."]
    open(os.path.join(HERE, "symulacja2.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


def symuluj_konce(rows, w, sciezek, dni, seed=3):
    """Sorted end values for 500 zł a month over `dni` sessions (end value scales with the monthly amount)."""
    rnd = random.Random(seed); out = []
    for _ in range(sciezek):
        path = []
        while len(path) < dni:
            s = rnd.randrange(0, len(rows) - BLOK); path += rows[s:s + BLOK]
        out.append(przebieg(path[:dni], w)[1])
    return sorted(out)


def cel_tekst(argumenty, podzial=None, kwota=500.0, sciezek=600):
    """/cel 40000 [lat]: monthly deposit needed for the target, and the chance with the current deposit."""
    try:
        cel = float(argumenty[0].replace(" ", "").replace(",", ".").lower().rstrip("zł").rstrip("k")) * (
            1000 if argumenty[0].lower().rstrip("zł").endswith("k") else 1)
        lat = int(argumenty[1]) if len(argumenty) > 1 else 5
        assert 1000 <= cel <= 10_000_000 and 1 <= lat <= 15
    except (IndexError, ValueError, AssertionError):
        return ("🎯 Napisz cel w złotych i opcjonalnie liczbę lat, np. <code>/cel 40000</code> albo "
                "<code>/cel 60000 8</code> (domyślnie 5 lat).")
    w = podzial or {"VWCE": .25, "TBSP": .35, "XEON": .40}
    konce = symuluj_konce(dane(), w, sciezek, 252 * lat)
    szansa = sum(k >= cel * WPLATA / kwota for k in konce) / len(konce)
    potrzeba = lambda q: cel / konce[int(q * len(konce))] * WPLATA   # monthly deposit reaching the target in (1-q) of paths
    zl = lambda x: ("%.0f zł" % x)
    nazwy = {"VWCE": "akcje świata", "EDO": "EDO", "TBSP": "obligacje PL", "XEON": "euro-gotówka"}
    return "\n".join([
        "🎯 <b>Cel: %s za %d %s</b> (%s)" % (zl(cel), lat, "lata" if lat in (2, 3, 4) else "lat",
                                             ", ".join("%g%% %s" % (100 * v, nazwy[k]) for k, v in w.items())),
        "",
        "Przy %s miesięcznie (razem %s wpłat): szansa na cel <b>%.0f%%</b>" % (zl(kwota), zl(kwota * 12 * lat), 100 * szansa),
        "Ile wpłacać miesięcznie, żeby się udało:",
        "• w połowie przypadków: %s" % zl(potrzeba(0.5)),
        "• w 9 przypadkach na 10: %s" % zl(potrzeba(0.1)),
        "<i>%d losowych przebiegów z historii 2008–2025, po kosztach. Limit IKE 2027: 30 099 zł rocznie. "
        "Historia nie gwarantuje przyszłości.</i>" % sciezek])


def horyzont_tekst(podzial=None, kwota=500.0, sciezek=400):
    """/horyzont: the same plan over 5, 10, 20 and 30 years (end value and chance of a fall over 10% and 20%)."""
    w = podzial or {"VWCE": .25, "TBSP": .35, "XEON": .40}
    rows = dane(); rnd = random.Random(5)
    zl = lambda x: "{:,.0f} zł".format(x).replace(",", " ")
    L = ["🧓 <b>Ten sam plan na dłużej</b> (%s zł miesięcznie, podział %s)" % (
        "%g" % kwota, "/".join("%g" % (100 * v) for v in w.values())), ""]
    for lat in (5, 10, 20, 30):
        konce, nad10, nad20 = [], 0, 0
        for _ in range(sciezek):
            path = []
            while len(path) < 252 * lat:
                s0 = rnd.randrange(0, len(rows) - BLOK); path += rows[s0:s0 + BLOK]
            dd, k, _ = przebieg(path[:252 * lat], w)
            konce.append(k * kwota / WPLATA); nad10 += dd < -0.10; nad20 += dd < -0.20
        konce.sort()
        L.append("• %d lat (wpłaty %s): typowo <b>%s</b>, gorzej (1 na 10) %s; spadek > 10%%: %.0f%%, > 20%%: %.0f%%" % (
            lat, zl(kwota * 12 * lat), zl(konce[len(konce) // 2]), zl(konce[len(konce) // 10]),
            100 * nad10 / sciezek, 100 * nad20 / sciezek))
    L += ["", "Im dłużej, tym większa szansa, że kiedyś przyjdzie duży spadek, ale też tym więcej czasu na odrobienie.",
          "<i>Losowane kawałki historii 2008–2025, bez podatku (IKE po 60. roku życia). Historia nie gwarantuje przyszłości; "
          "limity wpłat rosną co roku.</i>"]
    return "\n".join(L)


def koniec(lata, podzial=None, kwota=500.0, sciezek=300, seed=11):
    """Median and 1-in-10 end value after `lata` years of monthly deposits (sorted list of end values)."""
    w = podzial or {"VWCE": .25, "TBSP": .35, "XEON": .40}
    rows = dane(); rnd = random.Random(seed); out = []
    for _ in range(sciezek):
        path = []
        while len(path) < max(1, int(252 * lata)):
            s0 = rnd.randrange(0, len(rows) - BLOK); path += rows[s0:s0 + BLOK]
        out.append(przebieg(path[:max(1, int(252 * lata))], w)[1] * kwota / WPLATA)
    return sorted(out)


def przerwa_tekst(mies, podzial=None, kwota=500.0, lata=5):
    """4.7: what pausing deposits for `mies` months costs at the end of the plan."""
    pelny = koniec(lata, podzial, kwota)
    k = pelny[len(pelny) // 2] / (kwota * 12 * lata)   # typical growth of one deposited złoty
    strata = mies * kwota * k
    zl = lambda x: "{:,.0f} zł".format(x).replace(",", " ")
    return ("⏸ <b>Przerwa we wpłatach: %d mies.</b>\nNie wpłacisz %s; na koniec %d-letniego planu typowo zabraknie ok. %s "
            "(z zyskiem, który by przyniosły). Seria wpłat się przerwie, ale plan działa dalej; lepiej mniejsza kwota "
            "(/kwota 100) niż zero." % (mies, zl(mies * kwota), lata, zl(strata)))


def emerytura_tekst(rok_urodzenia, podzial=None, kwota=500.0, od_roku=2027):
    """4.8: IKE is tax-free at 60: the plan kept until then."""
    lata = max(1, rok_urodzenia + 60 - od_roku)
    if lata > 45:
        return "Podaj rok urodzenia, np. <code>/emerytura 1986</code>."
    k = koniec(lata, podzial, kwota, sciezek=200)
    zl = lambda x: "{:,.0f} zł".format(x).replace(",", " ")
    return ("🧓 <b>IKE do 60. urodzin (%d r.)</b>\n%d lat po %s miesięcznie: wpłaty %s, typowo <b>%s</b>, gorzej (1 na 10) "
            "%s. Po 60. roku życia (albo 55. z prawem do emerytury) wypłata z IKE jest bez podatku Belki.\n"
            "<i>Losowane kawałki historii 2008–2025, bez inflacji i podwyżek wpłat; historia nie gwarantuje przyszłości.</i>"
            % (rok_urodzenia + 60, lata, zl(kwota), zl(kwota * 12 * lata), zl(k[len(k) // 2]), zl(k[len(k) // 10])))


def podzial_tekst(liczby, sciezek=600):
    """/podzial 20 80 → VWCE/EDO; /podzial 25 35 40 → VWCE/TBSP/XEON. Message text in Polish."""
    global SCIEZEK
    try:
        xs = [float(x.replace(",", ".").rstrip("%")) for x in liczby]
    except ValueError:
        xs = []
    if len(xs) not in (2, 3) or any(x < 0 for x in xs) or not 99 <= sum(xs) <= 101:
        return ("🧮 Napisz udziały w procentach, razem 100:\n• <code>/podzial 20 80</code> – akcje świata (VWCE) / "
                "obligacje EDO\n• <code>/podzial 25 35 40</code> – VWCE / polskie obligacje (TBSP) / euro-gotówka (XEON)")
    w = ({"VWCE": xs[0] / 100, "EDO": xs[1] / 100} if len(xs) == 2 else
         {"VWCE": xs[0] / 100, "TBSP": xs[1] / 100, "XEON": xs[2] / 100})
    w = {k: v for k, v in w.items() if v > 0}
    stare, SCIEZEK = SCIEZEK, sciezek
    try:
        rows = dane(); s = symuluj(rows, w)
    finally:
        SCIEZEK = stare
    zl = lambda x: ("%.0f zł" % x).replace("-", "−")
    nazwy = {"VWCE": "akcje świata", "EDO": "EDO", "TBSP": "obligacje PL", "XEON": "euro-gotówka"}
    L = ["🧮 <b>Podział %s</b> (%s)" % ("/".join("%g" % x for x in xs), ", ".join("%g%% %s" % (100 * v, nazwy[k]) for k, v in w.items())),
         "", "500 zł miesięcznie przez 5 lat (30 000 zł), %d losowych przebiegów z historii 2008–2025:" % sciezek,
         "📉 Szansa spadku ponad 10%% od szczytu: <b>%.0f%%</b>" % (100 * s["nad10"]),
         "💰 Na koniec: typowo <b>%s</b>, gorzej (1 na 10) %s, lepiej (1 na 10) %s" % (zl(s["mediana"]), zl(s["zly"]), zl(s["dobry"])),
         "", "🌪 Gdybyś miał już 30 000 zł:"]
    for k, a, b in KRYZYSY:
        low, end = kryzys(rows, w, a, b)
        L.append("• %s: najgorzej %s, na koniec okresu %s" % (k, zl(low), zl(end)))
    if "EDO" in w:
        L.append("\n🏦 EDO na IKE tylko w PKO BP (IKE-Obligacje); jedno IKE i jedno IKZE na osobę.")
    L.append("<i>Po kosztach przewalutowania i wcześniejszego wykupu EDO. Historia nie gwarantuje przyszłości.</i>")
    return "\n".join(L)


if __name__ == "__main__":
    main()
