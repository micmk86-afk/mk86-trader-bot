"""Shared checks for lab tests, taken from the best YouTube methodology videos (see youtube/FILMY.md).
- losowy_blizniak: same number and lengths of trades, random entry days (the "coin flip test").
- sasiedzi: a result must survive the neighbouring settings, not depend on one number.
- dwumian / bonferroni: how unlikely a count of wins is, corrected for the number of tests."""
import math, random, statistics as st


def losowy_blizniak(dlugosci, ceny, koszt=0.0, n=200, seed=1):
    """Median total return of n random twins. dlugosci: holding lengths in bars; ceny: price list."""
    rnd = random.Random(seed); wyn = []
    for _ in range(n):
        e = 1.0
        for L in dlugosci:
            a = rnd.randrange(0, max(1, len(ceny) - L - 1)); e *= ceny[a + L] / ceny[a] - 2 * koszt
        wyn.append(e - 1)
    return st.median(wyn)


def sasiedzi(wyniki, ustawienie, prog=0.5):
    """wyniki: {setting: score} on an ordered 1-D grid. True when both neighbours keep at least prog of the score (and stay positive)."""
    klucze = sorted(wyniki); i = klucze.index(ustawienie); s = wyniki[ustawienie]
    if s <= 0:
        return False
    sas = [wyniki[klucze[j]] for j in (i - 1, i + 1) if 0 <= j < len(klucze)]
    return all(x > 0 and x >= prog * s for x in sas)


def dwumian(k, n, p=0.5):
    """P(X >= k) for X ~ Binomial(n, p)."""
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))


def bonferroni(alfa, testow):
    return alfa / testow
