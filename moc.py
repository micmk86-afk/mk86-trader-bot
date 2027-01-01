"""Point 2 (31.12.2026): say „nie wiem” when the data are too few. Information, not investment advice.

A test with 19 windows and t = 2.2 is not „brak przewagi”: it is „nie da się rozstrzygnąć”. This module gives every
result one of three verdicts and, for the unresolved ones, how many windows would be needed.
    moc.werdykt(n, srednia, sd)  or  moc.z_wynikow(lista_zwrotow)
Power 80% at the project's threshold t > 2.9 (Bonferroni): detectable mean = (2.9 + 0.84) × sd / √n.
"""
import math
import statistics as st

PROG_T = 2.9
Z_MOC = 0.84          # 80% power
ZAPAS = PROG_T + Z_MOC


def wykrywalna(n, sd):
    """Smallest mean per window that this test finds with 80% chance."""
    return ZAPAS * sd / math.sqrt(n) if n > 0 else float("inf")


def potrzeba_okien(srednia, sd):
    """Windows needed to detect a true mean of this size (None if the mean is not positive)."""
    return math.ceil((ZAPAS * sd / srednia) ** 2) if srednia > 0 and sd > 0 else None


def werdykt(n, srednia, sd):
    """(kod, opis): kod in 'przewaga', 'brak', 'nierozstrzygniete'. Means and sd as fractions (0.01 = 1%)."""
    if n < 3 or sd <= 0:
        return "nierozstrzygniete", "za mało danych (%d okien)" % n
    se = sd / math.sqrt(n)
    t = srednia / se
    if t > PROG_T:
        return "przewaga", "przewaga: t=%.2f > %.1f" % (t, PROG_T)
    if srednia + 2 * se < 0:
        return "brak", "brak przewagi: wynik wyraźnie ujemny (%.2f%% na okno, t=%.2f)" % (100 * srednia, t)
    if wykrywalna(n, sd) <= max(srednia, 0) or (srednia <= 0 and wykrywalna(n, sd) < 0.0025):
        return "brak", "brak przewagi: test był dość czuły (wykryłby %.2f%% na okno)" % (100 * wykrywalna(n, sd))
    ile = potrzeba_okien(srednia, sd)
    dalej = ("; żeby potwierdzić obecne %.2f%% na okno, potrzeba ok. %d okien" % (100 * srednia, ile)) if ile else ""
    return "nierozstrzygniete", "nie da się rozstrzygnąć: przy %d oknach wykryłbym dopiero %.2f%% na okno%s" % (
        n, 100 * wykrywalna(n, sd), dalej)


def z_wynikow(wyniki):
    wyniki = list(wyniki)
    if len(wyniki) < 3:
        return werdykt(len(wyniki), 0.0, 0.0)
    return werdykt(len(wyniki), st.fmean(wyniki), st.stdev(wyniki))


def z_t(n, srednia, t):
    """Verdict from a stored summary (n, mean, t), as in older result files."""
    if not t or n < 3:
        return werdykt(n, srednia, 0.0)
    return werdykt(n, srednia, abs(srednia * math.sqrt(n) / t))
