"""Kalendarz dywidend spółek z GPW (pomysł 4): ostatnia dywidenda, stopa z 12 miesięcy i miesiąc, w którym spółka
zwykle wypłaca (szacunek z lat poprzednich, nie ogłoszona data). Dane: Yahoo (dni odcięcia dywidendy).

python3 dywidendy.py          wysyła tabelę na grupę (komenda /dywidendy i raz w miesiącu z raportem Top Picks)
python3 dywidendy.py --druk   tylko wypisuje
"""
import collections, datetime as dt, json, os, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SPOLKI = {"PKO": "PKO BP", "PEO": "Pekao", "PZU": "PZU", "BHW": "Bank Handlowy", "MBK": "mBank", "KGH": "KGHM",
          "PKN": "Orlen", "LPP": "LPP", "OPL": "Orange Polska", "ALR": "Alior", "TXT": "Text", "ECH": "Echo",
          "MUR": "Murapol", "TEN": "Ten Square Games", "FRO": "Ferro", "MGT": "Mangata", "KTY": "Kęty", "XTB": "XTB",
          "DNP": "Dino", "PCO": "Pepco"}
MIES = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień", "październik",
        "listopad", "grudzień"]


def dane(sym):
    """(dividends [(date, PLN)], last price) for the last 6 years."""
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/%s.WA?period1=%d&period2=%d&interval=1d&events=div"
           % (sym, time.time() - 6 * 366 * 86400, time.time() + 86400))
    for i in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=20).read())["chart"]["result"][0]
            div = sorted((dt.datetime.fromtimestamp(int(k) + 21600, dt.timezone.utc).date(), v["amount"])
                         for k, v in d.get("events", {}).get("dividends", {}).items())
            return div, d["meta"].get("regularMarketPrice")
        except Exception:
            time.sleep(1 + i)
    return [], None


def opis(div, cena, dzis=None):
    """Last dividend, 12-month yield and the usual payout month (most common month of the cut-off date)."""
    dzis = dzis or dt.date.today()
    rok = [a for d, a in div if d > dzis - dt.timedelta(days=365)]
    stopa = sum(rok) / cena if cena and rok else 0.0
    zwykle = collections.Counter(d.month for d, _ in div if d > dzis - dt.timedelta(days=5 * 366))
    miesiac = zwykle.most_common(1)[0][0] if zwykle else None
    return {"ostatnia": div[-1] if div else None, "stopa": stopa, "miesiac": miesiac,
            "lat": len({d.year for d, _ in div}), "dzis": dzis}


def tabela(wyniki, dzis=None):
    dzis = dzis or dt.date.today()
    pln = lambda x: ("%.2f zł" % x).replace(".", ",")
    rows = sorted(wyniki.items(), key=lambda kv: -kv[1]["stopa"])
    L = ["💸 <b>Dywidendy spółek z GPW</b> (%s)" % dzis.strftime("%d.%m.%Y"), "",
         "<i>stopa z 12 miesięcy · ostatnia dywidenda · zwykle odcięcie w miesiącu</i>"]
    blisko = []
    for sym, o in rows:
        if not o["ostatnia"]:
            continue
        m = o["miesiac"]
        if m and (m - dzis.month) % 12 in (0, 1):
            blisko.append(SPOLKI.get(sym, sym))
        L.append("%s %s: <b>%s</b> · %s (%s) · %s" % (
            "🟢" if o["stopa"] >= 0.06 else "🟡" if o["stopa"] >= 0.03 else "⚪", SPOLKI.get(sym, sym),
            ("%.1f%%" % (100 * o["stopa"])).replace(".", ","), pln(o["ostatnia"][1]),
            o["ostatnia"][0].strftime("%d.%m.%Y"), MIES[m - 1] if m else "—"))
    if blisko:
        L += ["", "📅 Zwykle w tym lub następnym miesiącu: " + ", ".join(blisko)]
    L += ["", "<i>Miesiąc to szacunek z poprzednich lat, nie ogłoszona data. Wysoka stopa bywa jednorazowa. "
          "ETF-y w Twoim IKE (VWCE, ETFBTBSP, ETFBCASH) nie wypłacają dywidend, tylko je doliczają do ceny; "
          "w IKE nie płacisz od nich podatku Belki. Nie porada inwestycyjna.</i>"]
    return "\n".join(L)


def main():
    wyniki = {}
    for sym in SPOLKI:
        div, cena = dane(sym)
        if div:
            wyniki[sym] = opis(div, cena)
    return tabela(wyniki)


if __name__ == "__main__":
    t = main()
    if "--druk" in sys.argv:
        print(t)
    else:
        import notify
        notify.send(t, html=True)
