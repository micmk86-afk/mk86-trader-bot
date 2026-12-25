# Cała GPW (rynek główny) i sprawdzian tropu „budowlańcy od stycznia do czerwca” (reguła zapisana 25.12.2026, przed liczeniem)
Lista: 401 spółek z Bankier.pl (notowania akcji, 25.12.2026), 310 z tickerem Yahoo (gpw/spolki.json). Dane dzienne od 2000.
Ograniczenie: to dzisiejsze spółki, bez tych, które zniknęły z giełdy (zawyża wyniki).
Rynek do porównania: średnia z PKN, PKO, PZU, KGHM, Pekao (brak WIG w Yahoo). Dwie próby, Bonferroni na 2 (przedział 97,5%).

## Test 1: inni budowlańcy i deweloperzy (spółki NIE użyte w budowy/)
ARH, 1AT, DVL, ERB, MVP, TOR, TRK, UNI, ECH, MSW, MSZ, PXM, MSP, ELT, PRM, INK, ITB (wszystkie .WA).
Okno: kup 1 stycznia, sprzedaj 1 czerwca. Miara: średnia ze spółek w danym roku (zwrot minus koszyk rynku, koszt 1%).
**Zaliczony**, gdy średnia z lat 2001–2025 > 0, dolna granica (bootstrap po latach) > 0 i dodatnio w ≥ 60% lat.
Opisowo: na miesiąc sty→cze wobec cze→sty.

## Test 2: czy to ogólny polski efekt (wszystkie spółki z GPW)?
Średni miesięczny zwrot równego koszyka wszystkich spółek z danymi w miesiącach styczeń–maj minus w czerwcu–grudniu.
**Zaliczony**, gdy różnica > 0 w 2001–2012 i 2013–2025, a dolna granica w 2013–2025 (bootstrap po latach) > 0.

## Opis
Dla każdej spółki z ≥ 3 latami danych: zwrot roczny od 2015 (lub od debiutu), największy spadek, ostatni rok, odległość od szczytu.
