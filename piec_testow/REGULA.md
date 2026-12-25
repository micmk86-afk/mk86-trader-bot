# Testy A, B, C, D, G (reguła zapisana 25.12.2026, przed liczeniem)
Testy A, B, C, G to 4 próby: korekta Bonferroniego na 4 (dolne granice z przedziału 98,75%). D jest opisowy.
Koszt: 1% za pełny ruch (wejście + wyjście) przy akcjach i ETF-ach.

## A. Zakupy insiderów (SEC, zbiory Form 3/4/5, lata 2016–2025)
Zdarzenie: w ciągu 30 dni co najmniej 3 różnych insiderów kupuje akcje spółki na rynku (kod transakcji P), łącznie
≥ 100 000 USD. Wejście: pierwsza sesja po dniu zgłoszenia trzeciego zakupu. Miara: zwrot spółki przez 63 sesje (3 mies.)
minus zwrot SPY w tym samym czasie, po koszcie 1%. Zdarzenia tej samej spółki liczone najwyżej raz na 63 sesje.
**Zaliczony**, gdy średnia nadwyżka > 0 osobno w 2016–2020 i 2021–2025, a dolna granica (bootstrap po miesiącach
zdarzeń) w całym okresie > 0. Opisowo: 126 sesji.

## B. Struktura strachu (VIX / VIX3M, od 2006)
Sygnał: zamknięcie VIX > VIX3M (krótkoterminowy strach wyższy od 3-miesięcznego). Miara: zwrot S&P 500 przez kolejne
20 sesji po sygnale minus średni 20-sesyjny zwrot ze wszystkich dni. **Zaliczony**, gdy różnica > 0 w 2006–2015
i 2016–2025, dolna granica (bootstrap blokami 20 dni) w 2016–2025 > 0, a strategia „SPY 20 sesji po sygnale, inaczej
gotówka 2%/rok” po kosztach daje na dzień w rynku więcej niż zwykłe trzymanie.

## C. Dzień przed świętem giełdowym (S&P 500, ACWI, od 2000)
Dzień przed świętem: sesja, po której następuje dzień roboczy (pon–pt) bez notowań w USA. Miara: zwrot tego dnia minus
średni zwrot pozostałych dni. **Zaliczony**, gdy różnica > 0 w 2000–2012 i 2013–2025, a dolna granica w 2013–2025 > 0
(bootstrap po latach) dla S&P 500.

## D. Wycena (opis)
Brak dostępu do danych CAPE. Zastępczo: cena S&P 500 wobec średniej z 10 lat (miesięcznie, od 1985) i zwrot przez
kolejne 5 i 10 lat. Tylko opis, bez decyzji.

## G. Akcje po dużych spadkach (ok. 1 300 spółek z pamięci podręcznej swieta_skan, 2000–2025)
Sygnał na koniec miesiąca: akcja ≥ 40% pod swoim szczytem z 252 sesji. Trzymanie 63 sesje. Miara: zwrot minus średni
zwrot wszystkich akcji z danymi w tym samym czasie, po koszcie 1%. **Zaliczony**, gdy średnia nadwyżka > 0 w 2000–2012
i 2013–2025, a dolna granica (bootstrap po miesiącach) w 2013–2025 > 0. Opisowo: 21 i 252 sesje, próg 60%.
**Ostrzeżenie:** spółki w bazie to dzisiejsze spółki notowane; bankruci odpadli. To zawyża wynik kupowania spadków,
więc zaliczenie trzeba będzie traktować podejrzliwie.
Na koniec, opisowo: lista akcji, które dziś są ≥ 40% pod szczytem z roku (to nie jest rekomendacja).
