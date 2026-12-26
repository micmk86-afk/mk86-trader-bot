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
