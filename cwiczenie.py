"""Chart-reading exercise (/zgadnij, /gora, /dol): a past chart without its ending; the user guesses up or down for the next 20 sessions.
The score is compared with simply always saying "up", so it shows whether chart reading adds anything. Uses prognozy/model.pobierz."""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "prognozy"))
STAN = os.path.join(HERE, "status", "cwiczenie.json")
RYNKI = {"SPY": "S&P 500", "QQQ": "Nasdaq 100", "^GDAXI": "DAX", "GLD": "złoto", "BTC-USD": "bitcoin", "EURPLN=X": "euro w złotych", "PLN=X": "dolar w złotych"}
OKNO, HORYZONT = 120, 20


def wczytaj():
    return json.load(open(STAN)) if os.path.exists(STAN) else {"trafne": 0, "wszystkie": 0, "zawsze_w_gore_trafne": 0, "pytanie": None}


def zapisz(s):
    os.makedirs(os.path.dirname(STAN), exist_ok=True); json.dump(s, open(STAN, "w"), ensure_ascii=False, indent=0)


def losuj(seria, rnd):
    """Index of the last visible session: at least OKNO sessions before it and HORYZONT after it."""
    return rnd.randrange(OKNO, len(seria) - HORYZONT - 1)


def rysuj(seria, i, plik):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    c = [x for _, x in seria[i - OKNO + 1:i + 1]]
    fig, ax = plt.subplots(figsize=(7, 3.5), dpi=110)
    ax.plot(range(len(c)), c, color="#1f5fa8", lw=1.6)
    for n, kol in ((20, "#e0a000"), (50, "#999999")):
        sma = [sum(c[j - n + 1:j + 1]) / n if j >= n - 1 else None for j in range(len(c))]
        ax.plot(range(len(c)), sma, color=kol, lw=1, label="średnia %d" % n)
    ax.axvline(len(c) - 1, color="#c00", ls="--", lw=1)
    ax.set_title("Co dalej przez %d sesji? (rynek i data ukryte)" % HORYZONT, fontsize=10)
    ax.set_xticks([]); ax.legend(fontsize=7, loc="upper left"); fig.tight_layout(); fig.savefig(plik); plt.close(fig)


def nowe(rnd=None, pobierz=None):
    import model as M
    rnd = rnd or random.Random()
    sym = rnd.choice(sorted(RYNKI))
    seria = (pobierz or M.pobierz)(sym)
    i = losuj(seria, rnd)
    s = wczytaj()
    s["pytanie"] = {"sym": sym, "data": seria[i][0].isoformat(), "cena": seria[i][1], "po": seria[i + HORYZONT][1], "data_po": seria[i + HORYZONT][0].isoformat()}
    zapisz(s)
    plik = os.path.join(HERE, "status", "cwiczenie.png")
    rysuj(seria, i, plik)
    return plik


def odpowiedz(w_gore):
    s = wczytaj(); q = s.get("pytanie")
    if not q:
        return "Najpierw /zgadnij – pokażę wykres."
    wzrosl = q["po"] > q["cena"]
    traf = (w_gore == wzrosl)
    s["wszystkie"] += 1; s["trafne"] += int(traf); s["zawsze_w_gore_trafne"] += int(wzrosl); s["pytanie"] = None
    zapisz(s)
    n = s["wszystkie"]
    return ("%s <b>%s</b>\nTo był %s, %s. Przez %d sesji: %+.1f%% (do %s).\n\n"
            "Twój wynik: %d z %d (%.0f%%). Samo „zawsze w górę” dałoby %d z %d (%.0f%%).\n"
            "<i>Po ok. 50 próbach widać, czy czytanie wykresu daje Ci przewagę. Następny: /zgadnij</i>" % (
                "✅" if traf else "❌", "Trafione" if traf else "Nietrafione", RYNKI[q["sym"]], q["data"], HORYZONT, 100 * (q["po"] / q["cena"] - 1), q["data_po"],
                s["trafne"], n, 100 * s["trafne"] / n, s["zawsze_w_gore_trafne"], n, 100 * s["zawsze_w_gore_trafne"] / n))
