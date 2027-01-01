"""Paper crypto breakout, daily (rule W from mniej_popularne/REGULA.md), started 1.01.2027 at the user's request.
Information, not investment advice. No real orders.

Same rule as the test: signal on a daily close, trade on the next daily close; enter when the close is above the
highest close of the 20 previous days, exit when it is below the lowest of the 10 previous. 17 coins outside the top 10,
1000 zł per trade, cost 0.5% a side. Overnight CFD financing is NOT counted (LEKCJE_KRYPTO24.md R10).
Automatic brake (R6): after at least 100 closed trades, if the mean after costs is negative and clearly so
(moc.werdykt = 'brak'), the trader turns itself off and says so.
python3 krypto_wybicie.py          one daily step (idempotent per day); prints the state
"""
import datetime as dt, importlib.util, json, os, statistics as st, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import moc

PLIK = os.path.join(HERE, "paper", "krypto_wybicie.json")
KOSZT, NA_TRANS, MIN_HAMULEC = 0.005, 1000.0, 100
_spec = importlib.util.spec_from_file_location("mp_test", os.path.join(HERE, "mniej_popularne", "test.py"))
_mp = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mp)
MONETY = _mp.KRYPTO


def nowy_stan(dzis):
    return {"start": str(dzis), "ostatni_dzien": None, "otwarte": {}, "czeka": {}, "zamkniete": [], "wylaczony": None}


def wczytaj(dzis):
    return json.load(open(PLIK)) if os.path.exists(PLIK) else nowy_stan(dzis)


def hamulec(zamkniete):
    """(stop?, opis) by rule R6."""
    x = [t["netto"] for t in zamkniete]
    if len(x) < MIN_HAMULEC:
        return False, ""
    kod, opis = moc.werdykt(len(x), st.fmean(x), st.stdev(x))
    return (kod == "brak" and st.fmean(x) < 0), opis


def krok(stan, serie, dzis):
    """serie: {sym: [(date, close), ...]} with complete days only (before dzis). Returns list of message lines."""
    if stan.get("wylaczony") or stan.get("ostatni_dzien") == str(dzis):
        return []
    L = []
    for sym, ser in serie.items():
        if len(ser) < 22:
            continue
        d, c = ser[-1][0], [x[1] for x in ser]
        p = stan["czeka"].pop(sym, None)
        if p == "kup" and sym not in stan["otwarte"]:
            stan["otwarte"][sym] = {"od": str(d), "wejscie": c[-1]}
            L.append("🟢 Kup %s po %.4g USD (sygnał wybicia z wczoraj)" % (sym[:-4], c[-1]))
        elif p == "sprzedaj" and sym in stan["otwarte"]:
            o = stan["otwarte"].pop(sym)
            netto = (1 - KOSZT) ** 2 * c[-1] / o["wejscie"] - 1
            stan["zamkniete"].append({"sym": sym, "od": o["od"], "do": str(d), "wejscie": o["wejscie"], "wyjscie": c[-1], "netto": netto})
            L.append("🔴 Sprzedaj %s po %.4g USD: %+.1f%% (%+.0f zł po kosztach)" % (sym[:-4], c[-1], 100 * netto, NA_TRANS * netto))
        if sym in stan["otwarte"]:
            if c[-1] < min(c[-11:-1]):
                stan["czeka"][sym] = "sprzedaj"
        elif c[-1] > max(c[-21:-1]):
            stan["czeka"][sym] = "kup"
    stan["ostatni_dzien"] = str(dzis)
    stop, opis = hamulec(stan["zamkniete"])
    if stop:
        stan["wylaczony"] = str(dzis)
        L.append("⛔ Hamulec (R6): po %d transakcjach wynik wyraźnie ujemny – wybicie krypto wyłączone. %s" % (len(stan["zamkniete"]), opis))
    return L


def podsumowanie(stan):
    z = stan["zamkniete"]
    wynik = NA_TRANS * sum(t["netto"] for t in z)
    return "Razem od %s: %d zamkniętych, %+.0f zł; otwarte: %s." % (
        stan["start"], len(z), wynik, ", ".join(s[:-4] for s in stan["otwarte"]) or "brak")


def main():
    dzis = dt.datetime.now(dt.timezone.utc).date()
    stan = wczytaj(dzis)
    serie = {}
    for s in MONETY:
        try:
            serie[s] = [x for x in _mp.seria(s) if x[0] < dzis]
        except Exception as e:
            print("brak", s, type(e).__name__)
    L = krok(stan, serie, dzis)
    os.makedirs(os.path.dirname(PLIK), exist_ok=True)
    json.dump(stan, open(PLIK, "w"), ensure_ascii=False, indent=1)
    if L:
        import paper
        paper.say_sygnal("🪙 <b>Wybicie krypto (dzienne)</b>\n" + "\n".join(L) + "\n" + podsumowanie(stan)
                         + "\n<i>Bez kosztu finansowania nocnego CFD. To nie jest porada inwestycyjna.</i>", html=True)
    print("\n".join(L) or "bez zmian", "\n" + podsumowanie(stan))


if __name__ == "__main__":
    main()
