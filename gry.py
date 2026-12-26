"""Learning games in Telegram (paper only, no money):
/quiz – a market concept question with 4 answers (from szkola.LEKCJE); answer /a /b /c /d.
/plan – a past chart without its ending and 3 exit plans (hold 20 sessions, stop -5%/target +10%, stop -10%/target +20%);
        the user picks the plan they expect to earn most; answer /a /b /c. Costs are included, so the game also shows what stops and targets cost.
The score is always compared with a plain baseline (random guessing for /quiz, "always hold" for /plan)."""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "prognozy"))
STAN = os.path.join(HERE, "status", "gry.json")
LITERY = "abcd"
RYNKI = {"SPY": "S&P 500", "QQQ": "Nasdaq 100", "^GDAXI": "DAX", "GLD": "złoto", "BTC-USD": "bitcoin", "AAPL": "Apple", "NVDA": "Nvidia", "MSFT": "Microsoft"}
OKNO, HORYZONT, KOSZT = 120, 20, 0.0073 + 0.01   # spread ~0.73% plus 2 x 0.5% currency margin (XTB, kupno w USD z PLN)
PLANY = [("Trzymaj 20 sesji, bez stopu i celu", None, None), ("Stop −5%, cel +10%", 0.05, 0.10), ("Stop −10%, cel +20%", 0.10, 0.20)]


def wczytaj():
    s = json.load(open(STAN)) if os.path.exists(STAN) else {}
    for k in ("quiz", "plan"):
        s.setdefault(k, {"trafne": 0, "wszystkie": 0, "baza": 0})
    s.setdefault("pytanie", None)
    return s


def zapisz(s):
    os.makedirs(os.path.dirname(STAN), exist_ok=True); json.dump(s, open(STAN, "w"), ensure_ascii=False, indent=0)


def quiz(rnd=None):
    import szkola
    rnd = rnd or random.Random()
    idx = rnd.sample(range(len(szkola.LEKCJE)), 4)
    dobra = rnd.randrange(4)
    t, opis, _ = szkola.LEKCJE[idx[dobra]]
    s = wczytaj(); s["pytanie"] = {"gra": "quiz", "dobra": dobra, "lekcja": idx[dobra]}; zapisz(s)
    opcje = "\n".join("/%s – %s" % (LITERY[k], szkola.LEKCJE[j][0]) for k, j in enumerate(idx))
    return "🧠 <b>Quiz</b>: którego pojęcia dotyczy opis?\n<i>„%s”</i>\n\n%s" % (opis, opcje)


def wynik_planu(c, i, sl, tp):
    """Return of one exit plan from close c[i], checking closes for the next HORYZONT sessions, after costs."""
    e = c[i]
    for j in range(i + 1, i + HORYZONT + 1):
        if sl and c[j] <= e * (1 - sl):
            return c[j] / e - 1 - KOSZT       # a gap can skip past the stop, as in real trading
        if tp and c[j] >= e * (1 + tp):
            return tp - KOSZT
    return c[i + HORYZONT] / e - 1 - KOSZT


def rysuj(c, plik):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 3.5), dpi=110)
    ax.plot(range(len(c)), c, color="#1f5fa8", lw=1.6)
    e = c[-1]
    for k, (txt, sl, tp) in enumerate(PLANY[1:], 1):
        kol = ("#d73027", "#1a9850")
        ax.axhline(e * (1 - sl), color=kol[0], ls=":" if k == 1 else "--", lw=1, label="%s: stop" % LITERY[k].upper())
        ax.axhline(e * (1 + tp), color=kol[1], ls=":" if k == 1 else "--", lw=1, label="%s: cel" % LITERY[k].upper())
    ax.set_title("Kupujesz tutaj. Który plan zarobi najwięcej w %d sesji?" % HORYZONT, fontsize=10)
    ax.set_xticks([]); ax.legend(fontsize=7, loc="upper left", ncol=2); fig.tight_layout(); fig.savefig(plik); plt.close(fig)


def plan(rnd=None, pobierz=None):
    import model as M
    rnd = rnd or random.Random()
    sym = rnd.choice(sorted(RYNKI))
    seria = (pobierz or M.pobierz)(sym)
    i = rnd.randrange(OKNO, len(seria) - HORYZONT - 1)
    c = [x for _, x in seria]
    wyn = [wynik_planu(c, i, sl, tp) for _, sl, tp in PLANY]
    s = wczytaj(); s["pytanie"] = {"gra": "plan", "sym": sym, "data": seria[i][0].isoformat(), "wyniki": wyn}; zapisz(s)
    plik = os.path.join(HERE, "status", "gry.png")
    rysuj(c[i - OKNO + 1:i + 1], plik)
    podpis = ("🎯 <b>Gra: stop i cel</b>. Kupujesz na końcu wykresu. Który plan zarobi najwięcej przez %d sesji (po kosztach ok. 1,7%%)?\n%s"
              % (HORYZONT, "\n".join("/%s – %s" % (LITERY[k], p[0]) for k, p in enumerate(PLANY))))
    return plik, podpis


def odpowiedz(litera):
    s = wczytaj(); q = s.get("pytanie")
    if not q:
        return "Najpierw /quiz albo /plan."
    k = LITERY.find(litera)
    if q["gra"] == "quiz":
        import szkola
        traf = k == q["dobra"]; g = s["quiz"]; g["wszystkie"] += 1; g["trafne"] += int(traf)
        t, opis, prz = szkola.LEKCJE[q["lekcja"]]
        tekst = "%s Poprawna: <b>/%s – %s</b>\n<i>Przykład:</i> %s" % ("✅" if traf else "❌", LITERY[q["dobra"]], t, prz)
        baza = "losowe zgadywanie: 25%"
    else:
        if k > 2:
            return "W tej grze są tylko /a, /b i /c."
        w = q["wyniki"]; naj = max(range(3), key=lambda j: w[j])
        traf = w[k] >= w[naj] - 1e-12; g = s["plan"]; g["wszystkie"] += 1; g["trafne"] += int(traf); g["baza"] += int(w[0] >= w[naj] - 1e-12)
        tekst = ("%s To był %s od %s.\n%s\nNajlepszy: <b>/%s</b>." % ("✅" if traf else "❌", RYNKI[q["sym"]], q["data"],
                 "\n".join("/%s %s: %+.1f%%" % (LITERY[j], PLANY[j][0], 100 * w[j]) for j in range(3)), LITERY[naj]))
        baza = "samo „zawsze trzymaj” trafiłoby %d z %d" % (g["baza"], g["wszystkie"])
    s["pytanie"] = None; zapisz(s)
    return tekst + "\n\nTwój wynik: %d z %d (%.0f%%); %s.\nDalej: /%s" % (
        g["trafne"], g["wszystkie"], 100 * g["trafne"] / g["wszystkie"], baza, q["gra"])


# ---- live game (/live): today's real chart, guess higher or lower in 1 hour, settled later with the real price ----
LIVE_KRYPTO = {"BTC-USD": "bitcoin", "ETH-USD": "ethereum", "SOL-USD": "solana"}
LIVE_USA = {"SPY": "S&P 500", "QQQ": "Nasdaq 100", "NVDA": "Nvidia", "AAPL": "Apple", "ANT": "Anthropic"}
LIVE_H = 3600


def cena_txt(x):
    return "{:,.2f}".format(x).replace(",", " ") if x >= 100 else "%.4g" % x


def sesja_usa(t):
    """Regular US session in UTC (winter time 14:30–21:00, Mon–Fri), with an hour of margin before the close."""
    import datetime as dt
    d = dt.datetime.utcfromtimestamp(t)
    m = d.hour * 60 + d.minute
    return d.weekday() < 5 and 14 * 60 + 30 <= m <= 20 * 60


def swiece(sym, rng="5d", interval="5m"):
    import json as _j, urllib.request
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=%s&interval=%s" % (sym, rng, interval)
    r = _j.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    return [(t, o, h, l, c) for t, o, h, l, c in zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"]) if None not in (o, h, l, c)]


def rysuj_live(bary, nazwa, plik):
    import datetime as dt, matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 3.6), dpi=110)
    for k, (_, o, h, l, c) in enumerate(bary):
        kol = "#1a9850" if c >= o else "#d73027"
        ax.vlines(k, l, h, color=kol, lw=0.7)
        ax.add_patch(plt.Rectangle((k - 0.35, min(o, c)), 0.7, max(abs(c - o), 1e-9), color=kol))
    ax.axhline(bary[-1][4], color="#555", ls=":", lw=0.8)
    ax.set_title("%s – świece 15 min na żywo, ostatnia %s UTC. Wyżej czy niżej za godzinę?" % (
        nazwa, dt.datetime.utcfromtimestamp(bary[-1][0]).strftime("%d.%m %H:%M")), fontsize=9)
    tk = list(range(0, len(bary), 12)); ax.set_xticks(tk)
    ax.set_xticklabels([dt.datetime.utcfromtimestamp(bary[j][0]).strftime("%H:%M") for j in tk], fontsize=7)
    ax.grid(alpha=0.25); fig.tight_layout(); fig.savefig(plik); plt.close(fig)


def live(teraz=None, rnd=None, pobierz=None):
    import time
    teraz = teraz or time.time(); rnd = rnd or random.Random()
    rynki = dict(LIVE_KRYPTO, **(LIVE_USA if sesja_usa(teraz) else {}))
    sym = rnd.choice(sorted(rynki))
    bary = (pobierz or swiece)(sym, "5d", "15m")[-72:]
    s = wczytaj(); s.setdefault("live", {"trafne": 0, "wszystkie": 0, "baza": 0, "otwarte": []})
    s["live_pytanie"] = {"sym": sym, "nazwa": rynki[sym], "cena": bary[-1][4], "t": bary[-1][0]}
    zapisz(s)
    plik = os.path.join(HERE, "status", "gry_live.png")
    rysuj_live(bary, rynki[sym], plik)
    return plik, ("🔴 <b>Gra na żywo</b> (bez pieniędzy): %s, teraz %s. Za godzinę będzie wyżej czy niżej?\n/wyzej albo /nizej – rozliczę sam prawdziwą ceną."
                  % (rynki[sym], cena_txt(bary[-1][4])))


def typ_live(wyzej, teraz=None):
    import time
    teraz = teraz or time.time()
    s = wczytaj(); q = s.get("live_pytanie"); s.setdefault("live", {"trafne": 0, "wszystkie": 0, "baza": 0, "otwarte": []})
    if not q:
        return "Najpierw /live – pokażę wykres na żywo."
    s["live"]["otwarte"].append(dict(q, wyzej=bool(wyzej), termin=int(teraz) + LIVE_H)); s["live_pytanie"] = None
    zapisz(s)
    return "📝 Zapisane: %s %s niż %s. Wynik przyjdzie sam po godzinie (sprawdzam co 10 minut)." % (q["nazwa"], "wyżej" if wyzej else "niżej", cena_txt(q["cena"]))


def rozlicz_live(teraz=None, pobierz=None):
    """Settle guesses whose hour has passed, using the first 5-minute bar at or after the deadline. Returns messages to send."""
    import time
    teraz = teraz or time.time()
    s = wczytaj(); g = s.get("live")
    if not g or not g["otwarte"]:
        return []
    zostaja, wiad = [], []
    for o in g["otwarte"]:
        if teraz < o["termin"] + 300:
            zostaja.append(o); continue
        try:
            bary = (pobierz or swiece)(o["sym"], "5d", "5m")
        except Exception:
            zostaja.append(o); continue
        po = next((b for b in bary if b[0] >= o["termin"]), None)
        if po is None:                       # market closed since then: wait (crypto never closes; stocks settle next session)
            if teraz - o["termin"] > 4 * 86400:
                wiad.append("⏹ %s: brak notowań po terminie, typ anulowany." % o["nazwa"])
            else:
                zostaja.append(o)
            continue
        cena = po[1]; wzrosl = cena > o["cena"]
        traf = (o["wyzej"] == wzrosl)
        g["wszystkie"] += 1; g["trafne"] += int(traf); g["baza"] += int(wzrosl)
        wiad.append("%s <b>%s</b> – %s: %s → %s (%+.2f%%), typ: %s.\nNa żywo: %d z %d (%.0f%%); „zawsze wyżej”: %d z %d. Dalej: /live" % (
            "✅" if traf else "❌", "Trafione" if traf else "Nietrafione", o["nazwa"], cena_txt(o["cena"]), cena_txt(cena), 100 * (cena / o["cena"] - 1),
            "wyżej" if o["wyzej"] else "niżej", g["trafne"], g["wszystkie"], 100 * g["trafne"] / g["wszystkie"], g["baza"], g["wszystkie"]))
    g["otwarte"] = zostaja; zapisz(s)
    return wiad


def podsumowanie():
    """Friday summary of all learning games, each against its plain baseline; '' when nothing was played."""
    s = wczytaj(); lin = []
    try:
        import cwiczenie
        c = cwiczenie.wczytaj()
        if c["wszystkie"]:
            lin.append("/zgadnij: %d z %d (%.0f%%), „zawsze w górę” %d z %d" % (c["trafne"], c["wszystkie"], 100 * c["trafne"] / c["wszystkie"], c["zawsze_w_gore_trafne"], c["wszystkie"]))
    except Exception:
        pass
    g = s.get("live")
    if g and g["wszystkie"]:
        lin.append("/live: %d z %d (%.0f%%), „zawsze wyżej” %d z %d" % (g["trafne"], g["wszystkie"], 100 * g["trafne"] / g["wszystkie"], g["baza"], g["wszystkie"]))
    if s["plan"]["wszystkie"]:
        p = s["plan"]; lin.append("/plan: %d z %d, „zawsze trzymaj” %d z %d" % (p["trafne"], p["wszystkie"], p["baza"], p["wszystkie"]))
    if s["quiz"]["wszystkie"]:
        q = s["quiz"]; lin.append("/quiz: %d z %d (%.0f%%, los dałby 25%%)" % (q["trafne"], q["wszystkie"], 100 * q["trafne"] / q["wszystkie"]))
    if not lin:
        return ""
    return "🎮 <b>Twoje gry (od początku)</b>\n" + "\n".join(lin) + "\n<i>Przewaga jest wtedy, gdy po ok. 50 próbach bijesz prosty punkt odniesienia.</i>"
