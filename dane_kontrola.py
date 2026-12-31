"""Common price-data check for the live parts of the bot. Information, not investment advice.

Lessons from 31.12.2026: Yahoo served ETFSP500.WA with one-day jumps of over 300% (unadjusted unit changes), monthly
candles instead of daily ones, and a running monthly bar dated into the next month. straznik.py already checks dates;
this checks the prices themselves.
    problemy = dane_kontrola.sprawdz(daty, ceny, rodzaj="etf")   # [] when the series looks sane
"""
import datetime as dt

# the largest one-day move that can be real, by kind of instrument (anything bigger is treated as a data error)
PROG_SKOKU = {"etf": 0.25, "indeks": 0.25, "waluta": 0.15, "akcje": 0.6, "krypto": 0.6}
PROG_DZIURY = {"krypto": 3}      # days without a price; others: 10 (long holidays, 9/11 closure was 7)
PROG_STAROSCI = 7                # days since the last price


def _dzien(x):
    if isinstance(x, dt.datetime):
        return x.date()
    if isinstance(x, dt.date):
        return x
    if isinstance(x, (int, float)):
        return dt.datetime.fromtimestamp(x, dt.timezone.utc).date()
    return dt.date.fromisoformat(str(x)[:10])


def sprawdz(daty, ceny, rodzaj="etf", dzis=None):
    """List of problems in plain Polish; empty list = the series looks sane. None prices are skipped."""
    pary = [(_dzien(d), float(c)) for d, c in zip(daty, ceny) if c is not None]
    if len(pary) < 2:
        return ["za mało cen (%d)" % len(pary)]
    out = []
    if any(c <= 0 for _, c in pary):
        out.append("cena zero lub ujemna")
    dni = [d for d, _ in pary]
    if any(b < a for a, b in zip(dni, dni[1:])):
        out.append("daty nie rosną")
    if len(set(dni)) < len(dni):
        out.append("powtórzone daty")
    prog = PROG_SKOKU.get(rodzaj, 0.25)
    skoki = [(b[0], b[1] / a[1] - 1) for a, b in zip(pary, pary[1:]) if a[1] > 0 and abs(b[1] / a[1] - 1) > prog]
    if skoki:
        d, z = max(skoki, key=lambda x: abs(x[1]))
        out.append("skok ceny %+.0f%% w jeden dzień (%s), razem %d takich" % (100 * z, d, len(skoki)))
    dziura = max((b - a).days for a, b in zip(dni, dni[1:]))
    if dziura > PROG_DZIURY.get(rodzaj, 10):
        out.append("brak cen przez %d dni" % dziura)
    dzis = dzis or dt.date.today()
    if (dzis - dni[-1]).days > PROG_STAROSCI:
        out.append("ostatnia cena sprzed %d dni" % (dzis - dni[-1]).days)
    return out


def z_wykresu(wykres, rodzaj="etf", dzis=None):
    """Same check for a Yahoo chart result (ochrona.yahoo)."""
    return sprawdz(wykres["timestamp"], wykres["indicators"]["quote"][0]["close"], rodzaj, dzis)
