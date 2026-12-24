# Czy swapy XTB się zgadzają i czy dodatnie swapy dają zysk (24.12.2026)

## 1. Czy stawki XTB zgadzają się z ich wzorem
Stopy bazowe z FRED (bank centralny USA) na 21.12.2026: SOFR 4,17–4,18%, €STR 2,445%. Doba liczona jako 1/360 roku.

| Instrument | Wzór XTB | Wyliczone | W tabeli XTB | Zgadza się |
|---|---|---|---|---|
| Akcje USA CFD, kupno | −(SOFR + 4,5) / 360 | −0,02411% | −0,02411% | tak |
| Akcje USA CFD, sprzedaż | −(4,5 − SOFR) / 360 | −0,00089% | −0,00089% | tak |
| Akcje/ETF w euro, kupno | −(€STR + 4,5) / 360 | −0,01929% | −0,01929% | tak |
| Akcje/ETF w euro, sprzedaż | −(4,5 − €STR) / 360 | −0,00571% | −0,00571% | tak |
| DE40, kupno | −(€STR + 4,0) / 360 | −0,01790% | −0,017897% | tak |
| DE40, sprzedaż | (€STR − 4,0) / 360 | −0,00433% | −0,004325% | tak |
| US500, kupno | −(SOFR + 4,0) / 360 | −0,02272% | −0,022722% | tak |

XTB liczy uczciwie według swojego wzoru, ale marża jest duża: +4 do +4,5 punktu procentowego rocznie ponad stopę banku
centralnego. Na 2623 instrumentach 2314 kosztuje po obu stronach (kupno i sprzedaż), dodatni swap ma tylko 26.

## 2. Czy dodatnie swapy przynoszą zysk (carry trade)
Osiem par walutowych z najwyższym dodatnim swapem, trzymane w kierunku, w którym swap jest dodatni, przez ostatnie 5 lat
(kursy dzienne z Yahoo, swap według dzisiejszej tabeli, bez spreadu i dźwigni):

| Para | Swap | Kurs | Razem | Zmienność | Najgorsze 12 mies. |
|---|---|---|---|---|---|
| USDBRL (sprzedaż) | +5,0% | +0,1% | +5,1% | 14,4% | −23,0% |
| ZARJPY (kupno) | +3,0% | +4,4% | +7,4% | 13,5% | −18,4% |
| AUDCHF (kupno) | +2,8% | −3,1% | −0,4% | 9,2% | −16,3% |
| USDCHF (kupno) | +2,8% | −1,2% | +1,6% | 8,1% | −16,3% |
| GBPCHF (kupno) | +2,5% | −2,1% | +0,4% | 7,1% | −11,6% |
| CHFNOK (sprzedaż) | +2,5% | −3,5% | −1,0% | 9,9% | −20,8% |
| EURZAR (sprzedaż) | +2,3% | −1,3% | +0,9% | 11,0% | −22,5% |
| CHFPLN (sprzedaż) | +1,3% | −1,4% | −0,2% | 21,7% | −27,0% |

Średnio ok. +1,7% rocznie przy zmienności ok. 12% i najgorszym roku od −12% do −27%.
Waluty z wysokim oprocentowaniem zwykle tanieją i zjadają swap. Dla porównania XEON (euro-gotówka w IKE) daje ok. 2,4%
rocznie prawie bez ryzyka. Do tego wynik jest zawyżony: pary wybrałem według dzisiejszych swapów (wiedza z przyszłości),
a spread i przewalutowanie nie są wliczone. Z dźwignią 1:30 najgorszy rok zabrałby cały depozyt.

**Wniosek: nie.** Dodatnie swapy w XTB nie dają opłacalnego zysku w stosunku do ryzyka i łamią nasz limit spadku 10%.
Swapy są dla nas tylko kosztem, którego unikamy, zamykając CFD przed nocą (ORB zamyka o 15:55).
