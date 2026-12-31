"""Strażnik danych (pomysł 2): sprawdza, czy każda funkcja pobierająca ceny w projekcie daje to, co obiecuje.

Dwa razy Yahoo po cichu podał ceny miesięczne zamiast dziennych (zapytanie o „całą historię”), a raz październik
wpadał do września przy czasie letnim. Strażnik łapie takie błędy: dane dzienne muszą mieć ok. 250 sesji na rok
i przerwy nie dłuższe niż 8 dni (najdłuższe prawdziwe zamknięcie: 11.09.2001), miesięczne – żadnego brakującego miesiąca.
python3 straznik.py   (co tydzień w workflow testy; kod wyjścia 1 przy błędzie)
"""
import json, datetime as dt, importlib.util, os, statistics as st, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def modul(sciezka, nazwa):
    spec = importlib.util.spec_from_file_location(nazwa, os.path.join(HERE, sciezka))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def _daty(xs):
    out = []
    for x in xs:
        if isinstance(x, dt.datetime):
            out.append(x.date())
        elif isinstance(x, dt.date):
            out.append(x)
        else:
            out.append(dt.date.fromisoformat(str(x)[:10]))
    return sorted(set(out))


def dzienne_ok(daty, min_lat=0.0):
    """(ok, opis): daily data has ~250 sessions a year and no gap over 8 days (holidays, 9/11)."""
    d = _daty(daty)
    if len(d) < 20:
        return False, "za mało punktów (%d)" % len(d)
    przerwy = [(b - a).days for a, b in zip(d, d[1:])]
    lata = (d[-1] - d[0]).days / 365.25
    na_rok = len(d) / lata if lata else 0
    if st.median(przerwy) > 3 or max(przerwy) > 8:   # longest real closure: 11.09.2001 (7 days)
        return False, "to nie są dane dzienne (mediana przerwy %d dni, najdłuższa %d)" % (st.median(przerwy), max(przerwy))
    if lata > 0.5 and not 200 <= na_rok <= 270:
        return False, "%d sesji na rok zamiast ok. 250" % na_rok
    if lata < min_lat:
        return False, "historia tylko %.1f roku" % lata
    return True, "%d sesji, %s–%s" % (len(d), d[0], d[-1])


def miesieczne_ok(klucze):
    """Monthly data keyed 'YYYY-MM' (or (year, month)): no missing month between the first and the last."""
    ms = sorted("%d-%02d" % k if isinstance(k, tuple) else str(k)[:7] for k in klucze)
    if len(ms) < 6:
        return False, "za mało miesięcy (%d)" % len(ms)
    y, m = map(int, ms[0].split("-")); brak = []
    while "%d-%02d" % (y, m) <= ms[-1]:
        if "%d-%02d" % (y, m) not in set(ms):
            brak.append("%d-%02d" % (y, m))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return (not brak), ("brakuje: " + ", ".join(brak[:6])) if brak else "%d miesięcy, %s–%s" % (len(ms), ms[0], ms[-1])


def sprawdzenia():
    """(name, function returning data, kind, minimum years)."""
    ike_h = modul("ike_historia/test.py", "ike_h")
    sk = modul("skaner/test.py", "sk")
    rap = modul("raporty/test.py", "rap")
    skl = modul("sklepy/analiza.py", "skl")
    import dywidendy, rynki, wykresy
    kat = modul("katalizatory/katalizatory.py", "kat")
    return [
        ("ike_historia.hist (IKE, 2008+)", lambda: ike_h.hist("SPY"), "d", 15),
        ("skaner.dane (10 lat)", lambda: [r[0] for r in sk.dane("SPY")], "d", 9),
        ("raporty.dzienne (GPW)", lambda: rap.dzienne("PKO"), "d", 15),
        ("sklepy.miesieczne", lambda: skl.miesieczne("LPP.WA"), "m", 0),
        ("sklepy.miesieczne waluta", lambda: skl.miesieczne("PLN=X"), "m", 0),
        ("dywidendy.dane", lambda: [d for d, _ in dywidendy.dane("PZU")[0]], "x", 0),
        ("katalizatory.dzienne", lambda: kat.dzienne("SPY"), "d", 0),
    ]


def dziwne_swiece(prog=0.4):
    """3.9: daily moves above 40% in the stored daily data (data-daily): a data error or a real event to check."""
    import glob, gzip
    out = []
    for p in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data-daily", "*.json.gz"))):
        try:
            d = json.load(gzip.open(p))["chart"]["result"][0]
            c = [x for x in d["indicators"]["adjclose"][0]["adjclose"] if x]
        except Exception:
            continue
        sk = [i for i in range(1, len(c)) if abs(c[i] / c[i - 1] - 1) > prog]
        if sk:
            out.append("%s (%d)" % (os.path.basename(p).split(".")[0], len(sk)))
    return out


# 31.12.2026: prices of what the bot uses live (IKE ETFs, card of the day, P5, krypto24) – one-day jumps, gaps, staleness
CENY_NA_ZYWO = [("VWCE.DE", "etf"), ("ETFBTBSP.WA", "etf"), ("ETFBCASH.WA", "etf"), ("SPY", "etf"), ("QQQ", "etf"),
                ("GLD", "etf"), ("BTC-USD", "krypto"), ("USDPLN=X", "waluta"), ("EURPLN=X", "waluta")]


def ceny_na_zywo(pobierz=None):
    """[(symbol, problems)] for the live symbols; problems [] = fine."""
    import dane_kontrola, ochrona
    pobierz = pobierz or (lambda s: ochrona.yahoo(s, "1y", "1d"))
    out = []
    for sym, rodzaj in CENY_NA_ZYWO:
        try:
            out.append((sym, dane_kontrola.z_wykresu(pobierz(sym), rodzaj)))
        except Exception as e:
            out.append((sym, ["brak danych (%s)" % type(e).__name__]))
    return out


def main():
    bledy = 0
    for sym, problemy in ceny_na_zywo():
        bledy += bool(problemy)
        print("%s %-32s %s" % ("BŁĄD" if problemy else "OK ", "ceny " + sym, "; ".join(problemy) or "bez skoków, dziur i opóźnień"))
    dz = dziwne_swiece()
    print("%s %-32s %s" % ("INFO", "dziwne świece > 40% dziennie", ", ".join(dz[:10]) if dz else "brak"))
    for nazwa, f, typ, lat in sprawdzenia():
        try:
            dane = f()
            if typ == "d":
                ok, opis = dzienne_ok(list(dane), lat)
            elif typ == "m":
                ok, opis = miesieczne_ok(list(dane))
            else:
                ok, opis = True, "bez sprawdzenia odstępów"
        except Exception as e:
            ok, opis = False, "%s: %s" % (type(e).__name__, e)
        bledy += not ok
        print("%s %-32s %s" % ("OK " if ok else "BŁĄD", nazwa, opis))
    return bledy


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
