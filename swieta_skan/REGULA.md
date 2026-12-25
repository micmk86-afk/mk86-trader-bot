# Skan wszystkich spółek i ETF-ów: kto rośnie przed świętami? (reguła zapisana 25.12.2026, przed liczeniem)

**Okno:** kupno na zamknięciu pierwszej sesji 10.12 lub później, sprzedaż na zamknięciu ostatniej sesji przed 25.12
(ok. 10 sesji). **Lista:** wszystkie spółki, które kiedykolwiek były w S&P 500 (przezywalnosc/sklad.csv), o ile Yahoo ma
ich ceny, 36 spółek z GPW (data-gpw) i ok. 60 ETF-ów sektorowych, krajowych i surowcowych. Także mało znane.
**Wynik w oknie:** zwrot ponad rynek: dla USA i ETF-ów minus SPY w tym samym oknie, dla GPW minus średnia wszystkich
36 spółek z GPW.

**Wybór (lata 2000–2012):** 20 instrumentów z najwyższą średnią nadwyżką spośród tych, które biły rynek w co najmniej
9 z 13 lat (ok. 70%) i mają dane z co najmniej 10 lat.
**Sprawdzian (lata 2013–2025, których wybór nie widział):** koszyk tych 20 po kosztach: CFD 0,1% w obie strony razem,
prawdziwe akcje zagraniczne 1% (przewalutowanie). **Zaliczony, gdy** średnia nadwyżka koszyka po kosztach CFD > 0,
dolna granica 95% przedziału (bootstrap po latach) > 0 i koszyk bije rynek w ≥ 60% lat.
**Kontrola przypadku:** ilu „pewniaków” (≥ 9 z 13 lat) daje sam przypadek: to samo liczone dla losowego okna 10 sesji
w innym miesiącu (średnio z 20 losowań).
Jedna próba (prob 1).

## Dopisek przed liczeniem (25.12.2026, na prośbę właściciela): dłuższe okna
Ta sama procedura (wybór na 2000–2012, sprawdzian na 2013–2025, ten sam próg) dla dwóch okien:
**1 miesiąc:** kupno na pierwszej sesji od 25.11, sprzedaż na ostatniej sesji przed 25.12.
**2 miesiące:** kupno na pierwszej sesji od 25.10, sprzedaż na ostatniej sesji przed 25.12.
Koszt CFD za trzymanie: +0,7% (1 mies.) i +1,5% (2 mies.) do kosztu wejścia i wyjścia (8,8% rocznie).
Razem 3 okna, więc korekta Bonferroniego: przedział 98,3% zamiast 95%.

## Dopisek przed liczeniem (25.12.2026): spółki polecane w artykułach
IndependentTrader (23.12.2026): AMB.WA, LISP.SW, WWL.WA, BBY, ALE.WA, LPP.WA, SIG, FDX, V, MA, CARD.L, IGR.L.
StockWatch (19.12.2012): WWL.WA, COL.WA, GRL.WA, SEK.WA, LPP.WA, CCC.WA (Alma, Mieszko i Empik zniknęły z giełdy; brak danych = zaznaczone).
Te same 3 okna (10 sesji, 1 miesiąc, 2 miesiące przed 25.12), nadwyżka nad rynkiem (USA: SPY, Szwajcaria: EWL,
Wielka Brytania: EWU, GPW: średnia 36 spółek z data-gpw), lata 2000–2025, koszty jak wyżej.
Koszyk spółek z danego artykułu zaliczony, gdy średnia nadwyżka po kosztach > 0, dolna granica 98,3% przedziału > 0
i bije rynek w ≥ 60% lat. Dla listy StockWatch liczą się tylko lata 2013–2025, czyli po publikacji.
Trzecia lista, „ETF-y świąteczne” z wyszukiwarki (Zacks, 25.12.2026): XRT, RTH, ONLN, IBUY, XLY. Te same zasady.
