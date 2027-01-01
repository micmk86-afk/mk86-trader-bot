"""Loss-limiting warnings from the IPO studies (debiuty/, debiuty5/, 1.01.2027). Information, not investment advice.

Used by /sprawdz (risk card) and /kup (paper portfolio: a flagged buy needs a second, deliberate confirmation).
Each warning quotes the test it comes from; none of them is a forecast for a single company.
    ostrzezenia.flagi(ceny, waluta)  →  list of short Polish warnings ([] = nothing found)
"""
ROK = 252
MIESIAC = 21


def flagi(ceny, waluta="USD"):
    c = [x for x in ceny if x]
    if len(c) < 2:
        return []
    out = []
    if len(c) < ROK:
        out.append("🆕 Notowana krócej niż rok (debiut): z 726 debiutów w USA 2022–2026 na zysku jest tylko 22%, "
                   "typowy wynik −76%, 39% straciło ponad 90% (debiuty5/WYNIKI.md).")
        if len(c) > MIESIAC and c[MIESIAC] / c[0] - 1 < 0:
            out.append("📉 Słaby pierwszy miesiąc (%+.0f%%): debiuty ze słabym startem wypadały potem najgorzej "
                       "(najsłabsza piąta: średnio −120 pkt proc. wobec indeksu)." % (100 * (c[MIESIAC] / c[0] - 1)))
    if waluta == "USD" and c[-1] < 5:
        out.append("🪙 Cena poniżej 5 USD (spółka groszowa): wśród debiutów to głównie takie spółki traciły 90–100%; "
                   "duże skoki w górę są rzadkie i nie do przewidzenia.")
    rok = min(ROK, len(c) - 1)
    if c[-1] / c[-1 - rok] - 1 > 2.0:
        out.append("🔥 Wzrost o %+.0f%% w ostatnim roku: zwycięzcy roku w kolejnym roku wypadali średnio 15 pkt proc. gorzej "
                   "od indeksu, a 10 największych zwycięzców jest dziś 30–70%% poniżej szczytu." % (100 * (c[-1] / c[-1 - rok] - 1)))
    if c[-1] / max(c) - 1 < -0.7:
        out.append("🕳 Ponad 70% poniżej szczytu: tak kończyła większość przegranych debiutów – tanio nie znaczy okazja.")
    return out
