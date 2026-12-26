"""Daily live forecasts for all 30 market x horizon pairs, logged with a date and scored when the horizon passes (rule: prognozy/REGULA.md).
None of the 30 passed the study, so every forecast is labelled "bez przewagi" until a pair earns it."""
import datetime as dt, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import model as M

ZALICZONE = set()   # pairs that passed prognozy/WYNIKI.md (none on 26.12.2026)


def dzienny(kat, teraz):
    plik = os.path.join(kat, "prognozy_log.json")
    log = json.load(open(plik)) if os.path.exists(plik) else []
    dzis = teraz.date().isoformat()
    if any(p["zapisano"] == dzis for p in log):
        return
    vix = M.pobierz("^VIX")
    serie = {}
    for sym in M.RYNKI:
        try:
            serie[sym] = M.pobierz(sym)
        except Exception:
            continue
        d, X, c, _ = M.cechy(serie[sym], vix if sym in M.USA else None)
        for h in M.HORYZONTY:
            n = len(d) - h
            if n < 500:
                continue
            y = (c[h:h + n] > c[:n]).astype(int)
            m = M.model().fit(X[:n], y)
            p = float(m.predict_proba(X[-1:])[0, 1])
            log.append({"zapisano": dzis, "sym": sym, "h": h, "data_ceny": d[-1].isoformat(), "cena": float(c[-1]), "p_w_gore": round(p, 4),
                        "baza": round(float(y.mean()), 4), "sygnal": "%s|%d" % (sym, h) in ZALICZONE})
    # score forecasts whose horizon (in sessions) has passed
    for p in log:
        if "wynik" in p or p["sym"] not in serie:
            continue
        po = [x for dd, x in serie[p["sym"]] if dd > dt.date.fromisoformat(p["data_ceny"])]
        if len(po) >= p["h"]:
            p["wynik"] = 1 if po[p["h"] - 1] > p["cena"] else 0
    json.dump(log, open(plik, "w"), ensure_ascii=False, indent=0)
    ocen = [p for p in log if "wynik" in p]
    lin = ["# Prognozy na żywo – stan na %s" % dzis, "", "Model z prognozy/ (uczenie na całej przeszłości), 10 rynków × 1/5/21 sesji. "
           "Żadna para nie przeszła testu historycznego, więc to **nie są sygnały** – to sprawdzian na żywo. Nie porada inwestycyjna.", ""]
    if ocen:
        traf = np.mean([(p["p_w_gore"] > 0.5) == p["wynik"] for p in ocen]); zaw = np.mean([p["wynik"] for p in ocen])
        bm = np.mean([(p["p_w_gore"] - p["wynik"]) ** 2 for p in ocen]); bb = np.mean([(p["baza"] - p["wynik"]) ** 2 for p in ocen])
        lin += ["**Ocenione prognozy: %d** – trafność modelu %.1f%%, „zawsze w górę” %.1f%%; Brier model %.4f vs baza %.4f (mniej = lepiej)." % (
            len(ocen), 100 * traf, 100 * zaw, bm, bb), ""]
    else:
        lin += ["Jeszcze brak ocenionych prognoz (pierwsze po 1 sesji).", ""]
    lin += ["| rynek | horyzont | szansa „w górę” (model) | szansa bazowa |", "|---|---|---|---|"]
    for p in [x for x in log if x["zapisano"] == dzis]:
        lin.append("| %s | %d sesji | %.0f%% | %.0f%% |" % (p["sym"], p["h"], 100 * p["p_w_gore"], 100 * p["baza"]))
    open(os.path.join(kat, "PROGNOZY.md"), "w").write("\n".join(lin) + "\n")
