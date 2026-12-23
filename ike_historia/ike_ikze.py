"""A4: IKE czy IKZE przy wypłacie po 5 latach (przed 60/65 rokiem życia). Wpłaty co miesiąc, stały wynik roczny.

Zasady (stan prawny 2026): IKE – wcześniejsza wypłata: 19% od zysku. IKZE – wpłaty odliczasz od dochodu (zwrot podatku
12% lub 32%, przy liniowym 19%); wcześniejszy „zwrot” z IKZE: cała kwota doliczona do dochodu i opodatkowana skalą.
Zwrot podatku z IKZE zakładamy dołożony do zwykłego konta (zysk z niego płaci 19%).
"""
import sys

def sim(monthly=500, years=5, r=0.05, stawka=0.12, stawka_wyplata=None):
    stawka_wyplata = stawka if stawka_wyplata is None else stawka_wyplata
    m = (1 + r) ** (1 / 12) - 1
    ike = ikze = refund = 0.0
    for month in range(years * 12):
        ike = ike * (1 + m) + monthly
        ikze = ikze * (1 + m) + monthly
        refund *= 1 + m
        if month % 12 == 11:            # the tax refund arrives once a year, invested on a normal account
            refund += 12 * monthly * stawka
    paid = monthly * 12 * years
    refund_contrib = 12 * monthly * stawka * years
    ike_net = ike - 0.19 * max(0, ike - paid)
    ikze_net = ikze * (1 - stawka_wyplata) + refund - 0.19 * max(0, refund - refund_contrib)
    zwykle = ike_net  # a normal account taxes the same 19% on the gain at the end (ignoring tax on rebalancing)
    return paid, ike_net, ikze_net, zwykle

if __name__ == "__main__":
    for r in (0.03, 0.05, 0.07):
        for st, stw, opis in ((0.12, 0.12, "12% (próg do 120 tys.)"), (0.32, 0.32, "32%"), (0.12, 0.32, "12%, ale wypłata wpada w 32%")):
            p, a, b, _ = sim(r=r, stawka=st, stawka_wyplata=stw)
            print("wynik %d%%/rok, %-30s wpłacone %6.0f zł | IKE %7.0f zł | IKZE %7.0f zł | lepsze: %s" % (
                round(100 * r), opis, p, a, b, "IKE" if a > b else "IKZE"))
