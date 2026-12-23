# Test: ORB na spółkach „w grze” i wyjście na koniec dnia (zapisane 23.12.2026, przed wynikami)

Pomysł z badania C. Zarattini, A. Aziz i in. (2023/2024) o ORB na akcjach z USA: przewaga pojawiała się tylko
na spółkach z nietypowo dużym obrotem na otwarciu, z wyjściem na koniec dnia. Reguły niżej są naszym
odtworzeniem tego pomysłu, nie kopią badania. Dane: data-5m/ (sesje od 25.09.2026), spółki bez ETF-ów.

## Pomiary dla spółki w dniu d (tylko z 14 wcześniejszych sesji, bez zaglądania w przyszłość)
- RVOL = obrót pierwszej świecy 5-min / średni obrót pierwszej świecy z 14 poprzednich sesji.
- ATR14 = średni zakres dzienny (z uwzględnieniem luki od poprzedniego zamknięcia) z 14 poprzednich sesji.
- Spółka „w grze”: cena otwarcia > 5 USD, ATR14 > 0,50 USD, RVOL ≥ 1,0; bierzemy 20 z najwyższym RVOL.

## P. Spółki w grze, kierunek pierwszej świecy, wyjście na koniec dnia (strategia główna)
- Pierwsza świeca 5-min rosnąca → kupno, spadająca → sprzedaż (short), bez zmiany → brak transakcji.
- Wejście po otwarciu drugiej świecy. Stop = 10% ATR14 od wejścia. Bez celu: wyjście po otwarciu świecy 15:55.
- 1R = odległość do stopu.

## Warianty informacyjne (nie zmieniają werdyktu)
- A. Obecna reguła bota (zakres 15 min, stop w środku zakresu, cel 2R, 15:55) na 20 spółkach z listy, te same dni.
- B. Obecna reguła bota, ale codziennie na 20 spółkach w grze zamiast stałej listy.
- C. Obecna reguła bota na 20 spółkach z listy, bez celu 2R (wyjście 15:55).

## Koszty
Konto w USD (bez przewalutowania przy transakcji): 0,02% na stronę. Dodatkowo pokazany scenariusz 0,2% na stronę
(prowizja XTB za akcje po przekroczeniu miesięcznego limitu obrotu bez prowizji, do sprawdzenia w tabeli opłat XTB).

## Werdykt (P i B osobno)
- Średni wynik w R po kosztach 0,02% > 0, dolna granica 95% przedziału (bootstrap po dniach) > 0,
  wynik dodatni w obu połowach okresu.
- Uwaga: to tylko ok. 45 sesji po rozgrzewce. Nawet zaliczony test trafia do bota wyłącznie jako dodatkowy
  papierowy sygnał obok obecnego, a ostateczną ocenę dadzą nowe sesje zbierane codziennie w data-5m/.
