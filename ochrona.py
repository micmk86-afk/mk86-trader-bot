"""Information only, no orders:
1. /pozycja NVDA 100 – watch a real position: a message when the price nears the break-even level (within 3%) or falls 10%+ in a day.
   Levels live in prywatne/pozycje.json (git-ignored, kept in the Actions cache, backed up to the private chat).
2. Lock-up reminders for fresh listings: insiders may usually sell 90 and 180 days after the debut; a reminder 7 days before and on the day.
3. /sprawdz TICKER – a one-screen risk card before buying: swings, worst fall, return vs the S&P 500, currency cost."""
import datetime as dt, json, math, os, statistics as st, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(HERE, "prywatne", "pozycje.json")
DEBIUTY = {"ANT": ("Anthropic", dt.date(2026, 11, 19))}   # first trading day (Yahoo firstTradeDate)
BLISKO, SPADEK = 0.03, 0.10


def wczytaj():
    return json.load(open(PLIK)) if os.path.exists(PLIK) else {"pozycje": {}, "wyslane": []}


def zapisz(s):
    os.makedirs(os.path.dirname(PLIK), exist_ok=True); s["wyslane"] = s["wyslane"][-200:]
    json.dump(s, open(PLIK, "w"), ensure_ascii=False, indent=1)


def yahoo(sym, rng="5d", interval="1d"):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=%s&interval=%s" % (sym.replace("^", "%5E"), rng, interval)
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    return r


def liczba(x):
    return float(str(x).replace(",", "."))


def komenda_pozycja(args):
    s = wczytaj(); p = s["pozycje"]
    if not args:
        if not p:
            return "Brak obserwowanych pozycji. Dodaj: /pozycja NVDA 100 (cena w USD, przy której wychodzisz na zero)."
        return "👁 Obserwuję:\n" + "\n".join("%s – zero przy %.2f" % (k, v["zero"]) for k, v in sorted(p.items())) + "\nUsuń: /pozycja NVDA usun"
    sym = args[0].upper()
    if len(args) > 1 and args[1].lower() in ("usun", "usuń", "stop"):
        p.pop(sym, None); zapisz(s); return "🗑 Nie obserwuję już %s." % sym
    try:
        zero = liczba(args[1])
    except (IndexError, ValueError):
        return "Napisz np.: /pozycja NVDA 100"
    p[sym] = {"zero": zero}; zapisz(s)
    return ("👁 Obserwuję %s. Napiszę, gdy cena zbliży się na 3%% do %.2f (zero) albo spadnie o 10%%+ w ciągu dnia. "
            "To tylko informacja – nic nie kupuję ani nie sprzedaję." % (sym, zero))


def raz(s, klucz):
    if klucz in s["wyslane"]:
        return False
    s["wyslane"].append(klucz); return True


def sprawdz_pozycje(dzis=None, pobierz=None):
    """Messages to send now (deduplicated per day)."""
    s = wczytaj(); dzis = dzis or dt.date.today(); wiad = []
    for sym, v in s["pozycje"].items():
        try:
            r = (pobierz or yahoo)(sym, "5d", "1d")
            m = r["meta"]; cena = m["regularMarketPrice"]; wczoraj = m.get("chartPreviousClose") or m.get("previousClose")
            q = [x for x in r["indicators"]["quote"][0]["close"] if x]
            if len(q) >= 2:
                wczoraj = q[-2]
        except Exception:
            continue
        if cena <= v["zero"] * (1 + BLISKO) and raz(s, "%s|zero|%s" % (sym, dzis)):
            wiad.append("⚠️ <b>%s: %.2f USD</b> – %s ceny, przy której wychodzisz na zero (%.2f). Cena XTB „Sell” bywa trochę niższa. "
                        "To tylko informacja; decyzja należy do Ciebie." % (sym, cena, "poniżej" if cena < v["zero"] else "blisko", v["zero"]))
        if wczoraj and cena <= wczoraj * (1 - SPADEK) and raz(s, "%s|spadek|%s" % (sym, dzis)):
            wiad.append("📉 <b>%s: %+.1f%% dziś</b> (%.2f → %.2f). Duży ruch w ciągu dnia – spokojnie, sprawdź swój plan (/kryzys)." % (
                sym, 100 * (cena / wczoraj - 1), wczoraj, cena))
    for sym, (nazwa, debiut) in DEBIUTY.items():
        for dni in (90, 180):
            termin = debiut + dt.timedelta(days=dni)
            for przed, txt in ((7, "za tydzień"), (0, "dziś")):
                if dzis == termin - dt.timedelta(days=przed) and raz(s, "%s|lockup%d|%d" % (sym, dni, przed)):
                    wiad.append("🔓 <b>%s: %s mija %d dni od debiutu</b> (%s). Zwykle wtedy pracownicy i fundusze mogą zacząć sprzedawać akcje "
                                "(dokładną datę podaje prospekt). W teście 43 debiutów kursy po 3–6 miesiącach częściej słabły – to ostrzeżenie, nie prognoza."
                                % (nazwa, txt, dni, termin.strftime("%d.%m.%Y")))
    zapisz(s)
    return wiad


def karta(sym, pobierz=None):
    """/sprawdz TICKER – risk card from 5 years of daily data."""
    sym = sym.upper()
    try:
        r = (pobierz or yahoo)(sym, "5y", "1d")
        spy = (pobierz or yahoo)("SPY", "5y", "1d")
    except Exception:
        return "Nie znalazłem %s w Yahoo. Spróbuj symbolu z Yahoo, np. AAPL, NVDA, ANT, CDR.WA." % sym
    def seria(x):
        c = x["indicators"].get("adjclose", [{}])[0].get("adjclose") or x["indicators"]["quote"][0]["close"]
        return [(t, v) for t, v in zip(x["timestamp"], c) if v]
    d = seria(r); sp = dict(seria(spy)); c = [v for _, v in d]
    if len(c) < 20:
        return "Za mało notowań %s." % sym
    zm = [c[i] / c[i - 1] - 1 for i in range(1, len(c))]
    szczyt, dd = c[0], 0
    for v in c:
        szczyt = max(szczyt, v); dd = min(dd, v / szczyt - 1)
    rok = min(252, len(c) - 1); wr = c[-1] / c[-1 - rok] - 1
    t0, t1 = d[-1 - rok][0], d[-1][0]
    s0 = sp.get(t0) or sp[min(sp, key=lambda t: abs(t - t0))]; s1 = sp.get(t1) or sp[min(sp, key=lambda t: abs(t - t1))]
    vol = st.pstdev(zm) * math.sqrt(252); vol_spy = st.pstdev([b / a - 1 for a, b in zip(list(sp.values())[:-1], list(sp.values())[1:])]) * math.sqrt(252)
    waluta = r["meta"].get("currency", "?")
    koszt = "przewalutowanie XTB 0,5% przy kupnie i 0,5% przy sprzedaży + spread" if waluta != "PLN" else "bez przewalutowania (PLN), tylko spread"
    lin = ["🔎 <b>Karta ryzyka: %s</b> (%s, %s dni notowań w danych)" % (sym, waluta, len(c)),
           "Wahania: %.0f%% rocznie (S&P 500: %.0f%%) – %s" % (100 * vol, 100 * vol_spy, "bardzo duże" if vol > 2 * vol_spy else "duże" if vol > 1.3 * vol_spy else "umiarkowane"),
           "Typowy ruch dzienny: ±%.1f%%, najgorszy dzień: %.1f%%" % (100 * st.pstdev(zm), 100 * min(zm)),
           "Największy spadek od szczytu: %.0f%%" % (100 * dd),
           "Od szczytu dziś: %.0f%%" % (100 * (c[-1] / max(c) - 1)),
           "%s: %+.0f%% (S&P 500 w tym czasie: %+.0f%%)" % ("Ostatni rok" if rok == 252 else "Od debiutu (%d sesji)" % rok, 100 * wr, 100 * (s1 / s0 - 1)),
           "Koszt: %s." % koszt]
    if len(c) < 252:
        lin.append("⚠️ Mniej niż rok notowań – mała historia, wszystkie liczby mało pewne.")
    import ostrzezenia
    lin += ostrzezenia.flagi(c, waluta)
    if "." not in sym:
        lin.append("📰 Emisje akcji, ostrzeżenia giełdy i nagłówki: /wiadomosci %s" % sym)
    lin.append("<i>Opis ryzyka, nie rekomendacja. To nie jest porada inwestycyjna.</i>")
    return "\n".join(lin)
