"""Discipline and risk for real trading in XTB (sector 5) plus the decision journal (ideas 1.9 and 1.10).

Results are kept in R (multiples of the planned risk) and percent, never in złoty: the repository is public.
Telegram commands (komendy.py):
  /przed                    checklist before a trade (5.2, 5.6)
  /dzwignia 5               what leverage does to the account (5.3)
  /transakcja AAPL -1 kliknąłem [cena 231,5] [powód...]   journal entry (1.9, 1.10, 5.1, 5.4, 5.8)
  /dyscyplina               weekly compliance score (5.7)
  /seria                    the worst losing streak that is normal for ORB (5.9)
  /emocje                   what panic selling cost on history (5.5)
"""
import datetime as dt, gzip, json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(HERE, "prywatne", "dyscyplina.json")   # private (prywatne.py)
DOMYSLNE = {"limit_dzienny_R": -2.0, "limit_tygodniowy_transakcji": 10, "chlodzenie_h": 24,
            "max_konto_handel_proc": 5, "wpisy": []}
LISTA = [
    "Czy ta transakcja jest w moim planie (sygnał bota albo zapisana reguła), a nie z nudów lub emocji?",
    "Czy znam stop-loss i cel, zanim kliknę?",
    "Czy ryzyko to najwyżej 0,5% konta do handlu (1R)?",
    "Czy w koncie do handlu jest najwyżej 5% moich oszczędności, a reszta w IKE?",
    "Czy nie jestem dziś w chłodzeniu po przekroczeniu limitu straty?",
    "Czy nie ma dziś wyników spółki ani decyzji banku centralnego (sprawdź /katalizatory)?",
    "Czy kupuję zleceniem z limitem, a nie „po każdej cenie”?",
]


def wczytaj():
    d = json.loads(json.dumps(DOMYSLNE))
    if os.path.exists(PLIK):
        d.update(json.load(open(PLIK)))
    return d


def zapisz(d):
    os.makedirs(os.path.dirname(PLIK), exist_ok=True)
    json.dump(d, open(PLIK, "w"), ensure_ascii=False, indent=1)


def pl(x, f="%g"):
    """A number with a Polish decimal comma."""
    return (f % x).replace(".", ",")


def liczba(s):
    return float(s.replace(",", ".").replace("R", "").replace("r", ""))


def przed():
    d = wczytaj()
    return "\n".join(["✅ <b>Lista przed transakcją</b> (odpowiedz sobie „tak” na każde):", ""] +
                     ["%d. %s" % (i + 1, x) for i, x in enumerate(LISTA)] +
                     ["", "Choć jedno „nie” = nie klikam. Limit dnia: %sR, potem %d h przerwy." % (
                         pl(d["limit_dzienny_R"]), d["chlodzenie_h"])])


# Overnight financing from XTB's tables in force from 21.12.2026 (public documents, daily rates, charged every night
# including weekends): stock/ETF CFD long = base rate + 4.5 pp a year; index CFD long DE40 and US500 per day.
XTB_NOC = {"akcje USA (CFD)": 0.0002411, "akcje/ETF w euro (CFD)": 0.0001929, "US500": 0.00022722, "DE40": 0.00017897}


def _aktualne():
    """Refresh XTB_NOC from xtb/koszty.json (read weekly from XTB's tables); keep the defaults if it is missing."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("xtb_koszty", os.path.join(HERE, "xtb", "koszty.py"))
        k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
        for nazwa, sym in (("akcje USA (CFD)", "AAPL.US"), ("US500", "US500"), ("DE40", "DE40")):
            XTB_NOC[nazwa] = k.stawka(sym, XTB_NOC[nazwa])
    except Exception:
        pass


def koszt_nocy(dni=30, nominal=1000.0, rodzaj="akcje USA (CFD)"):
    """Financing a long CFD costs per `dni` calendar days on `nominal` (account currency)."""
    return nominal * XTB_NOC[rodzaj] * dni


def dzwignia(args):
    _aktualne()
    try:
        x = liczba(args[0]) if args else 5.0
    except ValueError:
        return "Podaj dźwignię, np. <code>/dzwignia 5</code>"
    return ("⚖️ <b>Dźwignia 1:%s</b>\nRuch kursu o 1%% to %s%% Twojego depozytu. Ruch o %s%% przeciw Tobie zabiera "
            "cały depozyt.\nWedług ostrzeżeń KNF większość klientów detalicznych traci na CFD. Na start: bez dźwigni "
            "albo z ryzykiem 0,5%% konta na transakcję.\n\n🌙 <b>Koszt trzymania przez noc (z aktualnych tabel XTB)</b>: "
            "kupiona akcja USA na CFD kosztuje ok. %s%% wartości pozycji dziennie, czyli ok. %s%% rocznie (liczone "
            "także w weekendy). Przy dźwigni 1:%s to ok. %s%% Twojego depozytu rocznie. Dlatego CFD tylko w ciągu dnia "
            "(nasze ORB zamyka o 15:55), a na lata zwykłe ETF-y w IKE (VWCE: 0,14%% rocznie)." % (
                pl(x), pl(x), pl(100 / x, "%.1f"), pl(XTB_NOC["akcje USA (CFD)"] * 100, "%.4f"),
                pl(XTB_NOC["akcje USA (CFD)"] * 36500, "%.1f"), pl(x), pl(XTB_NOC["akcje USA (CFD)"] * 36500 * x, "%.0f")))


def _cena_sygnalu(ticker, dzien):
    try:
        led = json.load(open(os.path.join(HERE, "paper", "ledger.json")))
    except Exception:
        return None
    for t in reversed(led["orb"]["closed"] + list(led["orb"].get("open") or [])):
        if isinstance(t, dict) and t.get("symbol") == ticker and t.get("date") == dzien:
            return t.get("entry")
    return None


def transakcja(args, teraz=None):
    """/transakcja TICKER WYNIK_R [kliknąłem|pominąłem] [cena X] [powód...]"""
    teraz = teraz or dt.datetime.now()
    if len(args) < 2:
        return ("Przykład: <code>/transakcja AAPL -1 kliknąłem cena 231,5 bo był sygnał</code>\n"
                "Wynik w R (−1 = stop, +2 = cel); bez kwot w złotych.")
    d = wczytaj()
    ticker = args[0].upper()
    try:
        r = liczba(args[1])
    except ValueError:
        return "Drugie słowo to wynik w R, np. -1 albo 2"
    reszta = [a.lower() for a in args[2:]]
    klik = not any(a.startswith("pomin") for a in reszta)
    cena, powod = None, []
    i = 0
    while i < len(reszta):
        if reszta[i] == "cena" and i + 1 < len(reszta):
            try:
                cena = liczba(reszta[i + 1]); i += 2; continue
            except ValueError:
                pass
        if not reszta[i].startswith(("klikn", "pomin")):
            powod.append(args[2 + i])
        i += 1
    dzien = teraz.date().isoformat()
    chlodzenie = d.get("chlodzenie_do")
    w_chlodzeniu = bool(chlodzenie and teraz.isoformat() < chlodzenie and klik)
    wpis = {"czas": teraz.isoformat(timespec="minutes"), "ticker": ticker, "R": r, "kliknal": klik,
            "powod": " ".join(powod)[:120], "w_chlodzeniu": w_chlodzeniu}
    syg = _cena_sygnalu(ticker, dzien)
    if cena and syg:
        wpis["poslizg_proc"] = round(100 * (cena / syg - 1), 3)
    d["wpisy"].append(wpis)
    L = ["📝 Zapisane: %s %sR (%s)" % (ticker, pl(r, "%+g"), "kliknięte" if klik else "pominięte")]
    if "poslizg_proc" in wpis:
        L.append("🔎 Poślizg: kupione po cenie %s%% od ceny sygnału" % pl(wpis["poslizg_proc"], "%+.2f"))
    if w_chlodzeniu:
        L.append("⛔ To było w czasie chłodzenia po limicie straty. Zapisuję jako złamanie zasady.")
    dzis = sum(x["R"] for x in d["wpisy"] if x["czas"][:10] == dzien and x["kliknal"])
    if klik and dzis <= d["limit_dzienny_R"]:
        d["chlodzenie_do"] = (teraz + dt.timedelta(hours=d["chlodzenie_h"])).isoformat(timespec="minutes")
        L.append("🛑 Dziś już %sR: limit dnia (%sR) osiągnięty. Koniec na dziś, przerwa %d h." % (
            pl(dzis, "%+g"), pl(d["limit_dzienny_R"]), d["chlodzenie_h"]))
    kl = [x for x in d["wpisy"] if x["kliknal"]][-3:]
    if klik and len(kl) == 3 and all(x["R"] < 0 for x in kl) and not d.get("chlodzenie_do", "") > teraz.isoformat():
        # 3 losing clicks in a row: a pause for the person (youtube/WYNIKI.md: it guards against revenge trading,
        # but it is not applied to the bot's signals, where it hurt)
        d["chlodzenie_do"] = (teraz + dt.timedelta(hours=d["chlodzenie_h"])).isoformat(timespec="minutes")
        L.append("🧊 Trzy straty z rzędu. Automatyczna przerwa %d h dla Ciebie: to moment, w którym ludzie najczęściej "
                 "„odbijają się” zbyt dużą transakcją. Sygnały bota idą dalej normalnie." % d["chlodzenie_h"])
    tydz = [x for x in d["wpisy"] if x["kliknal"] and x["czas"][:10] > (teraz.date() - dt.timedelta(days=7)).isoformat()]
    if len(tydz) > d["limit_tygodniowy_transakcji"]:
        L.append("⚠️ %d transakcji w 7 dni, więcej niż %d. Za częsty handel zjada wynik kosztami."
                 % (len(tydz), d["limit_tygodniowy_transakcji"]))
    zapisz(d)
    return "\n".join(L)


def zgodnosc(teraz=None):
    """5.7: weekly score 1–10 from the journal."""
    teraz = teraz or dt.datetime.now()
    d = wczytaj()
    od = (teraz.date() - dt.timedelta(days=7)).isoformat()
    w = [x for x in d["wpisy"] if x["czas"][:10] > od]
    if not w:
        return "📏 Dyscyplina: w tym tygodniu brak wpisów w dzienniku (/transakcja). Brak handlu też jest w porządku."
    zle = sum(1 for x in w if x.get("w_chlodzeniu")) + max(0, sum(1 for x in w if x["kliknal"]) - d["limit_tygodniowy_transakcji"])
    bez_powodu = sum(1 for x in w if x["kliknal"] and not x.get("powod"))
    wynik = max(1, 10 - 3 * zle - bez_powodu)
    pol = [x["poslizg_proc"] for x in w if "poslizg_proc" in x]
    return ("📏 <b>Dyscyplina tygodnia: %d/10</b>\nWpisy: %d, kliknięte: %d, wynik %sR; złamane zasady: %d; "
            "bez zapisanego powodu: %d%s" % (wynik, len(w), sum(1 for x in w if x["kliknal"]),
                                             pl(round(sum(x["R"] for x in w if x["kliknal"]), 2), "%+g"), zle, bez_powodu,
                                             ("; średni poślizg %s%%" % pl(sum(pol) / len(pol), "%+.2f")) if pol else ""))


def seria(n_sym=2000, n=100, seed=3):
    """5.9: worst losing streak in 100 ORB trades, from the backtest's exit mix (stop −1R, target +2R, the rest ≈ 0)."""
    try:
        e = json.load(open(os.path.join(HERE, "report-2bps.json")))["results"][0]["exits"]
    except Exception:
        e = {"stop": 3307, "target": 1052, "flat": 3077}
    tot = e["stop"] + e["target"] + e["flat"]
    p_stop = e["stop"] / tot
    rnd = random.Random(seed)
    najg = []
    for _ in range(n_sym):
        best = cur = 0
        for _ in range(n):
            cur = cur + 1 if rnd.random() < p_stop else 0
            best = max(best, cur)
        najg.append(best)
    najg.sort()
    return ("🎲 <b>Normalna seria strat dla ORB</b> (na 100 transakcji)\nTypowo najdłuższa seria stopów z rzędu: %d; "
            "w 1 na 10 przypadków: %d lub więcej. Seria do %d stopów nie oznacza, że strategia się zepsuła; "
            "dłuższa to sygnał do sprawdzenia." % (najg[len(najg) // 2], najg[int(0.9 * len(najg))], najg[int(0.9 * len(najg))]))


def emocje():
    """5.5: holding SPY vs selling after a 10% fall and buying back only after it regains the old peak."""
    try:
        d = json.load(gzip.open(os.path.join(HERE, "data-daily", "SPY.json.gz")))["chart"]["result"][0]
        c = [x for x in d["indicators"]["adjclose"][0]["adjclose"] if x]
    except Exception:
        return "Brak danych SPY."
    gotowka, akcje, szczyt, w_rynku, wyjscie = 0.0, 1.0, c[0], True, 0
    for p in c:
        if w_rynku:
            szczyt = max(szczyt, p)
            if p <= 0.9 * szczyt:
                gotowka, w_rynku, wyjscie = akcje * p, False, szczyt
        elif p >= wyjscie:
            akcje, w_rynku, szczyt = gotowka / p, True, p
    panika = akcje * c[-1] / c[0] if w_rynku else gotowka / c[0]
    trzymanie = c[-1] / c[0]
    return ("😨 <b>Ile kosztuje sprzedaż w panice</b> (SPY, ostatnie 10 lat)\nTrzymanie: 1 zł → %s zł. Sprzedaż po "
            "spadku o 10%% i powrót dopiero po odrobieniu szczytu: 1 zł → %s zł.\nRóżnica to cena emocji; dlatego "
            "plan na kryzys mówi: nie sprzedaję." % (pl(trzymanie, "%.2f"), pl(panika, "%.2f")))


def zasada_dnia(dzien=None):
    """5.10: one rule each morning, rotating through the checklist and the crisis plan."""
    dzien = dzien or dt.date.today()
    try:
        import ike
        reguly = LISTA + ike.wczytaj()["plan_kryzysowy"]
    except Exception:
        reguly = LISTA
    return "🧭 Zasada dnia: " + reguly[dzien.toordinal() % len(reguly)]
