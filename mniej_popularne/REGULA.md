# Mniej popularne krypto i ETF-y – reguła zapisana PRZED liczeniem (1.01.2027)

Prośba: „wyłącz krypto24 i zastosuj inne testy na mniej popularnych krypto lub ETF; interesują mnie zyski i straty teraz
na 1000 transakcji”. Tylko papier i historia, bez zleceń. Informacja, nie porada inwestycyjna.
Stosuje lekcje z LEKCJE_KRYPTO24.md (rzadki handel, realne koszty, najpierw historia).

## Instrumenty (dane dzienne Yahoo, skorygowane)
- **Krypto spoza pierwszej dziesiątki (17):** LTC BCH XLM ALGO HBAR VET ATOM NEAR FIL XTZ EOS ZEC DASH ETC MANA SAND AAVE (para z USD).
  UNI odpada – Yahoo nie daje danych.
- **Niszowe ETF-y USA (20):** URA LIT REMX COPX SIL GDXJ KWEB ARKG TAN PBW XME EWZ EWW TUR EPOL VNM THD ECH PICK MOO.

## Koszty (konto PLN w XTB, na stronę)
- Krypto: **0,5%** (spread CFD na mniej płynnych monetach; bez kosztu finansowania nocnego – czyli wynik jest i tak zbyt łaskawy).
- ETF-y: **0,7%** = przewalutowanie 0,5% + spread 0,2% (niszowe ETF-y mają szerszy spread niż SPY).

## Trzy reguły (dzienne, sygnał na zamknięciu, wejście na następnym zamknięciu, tylko kupno, 1000 zł na transakcję)
- **T – trend:** wejście, gdy średnia 20 sesji przecina w górę średnią 100; wyjście przy przecięciu w dół.
- **W – wybicie:** wejście, gdy zamknięcie > najwyższe zamknięcie z 20 poprzednich sesji; wyjście, gdy < najniższe z 10.
- **O – odbicie:** wejście, gdy RSI(2) < 10 i zamknięcie > średnia 200; wyjście, gdy zamknięcie > średnia 5 albo po 10 sesjach.

## Sprawdzian (6 testów: 3 reguły × 2 grupy)
- **Historia:** transakcje zamknięte przed 1.01.2024 (najnowsze 1000, jeśli jest więcej).
- **Sejf (teraz):** transakcje otwarte od 1.01.2024 (najnowsze 1000). Sejf otwierany raz dla tego pomysłu, po zapisaniu tej reguły (SEJF.md).
- Miara: średni wynik netto na transakcję; t-statystyka; poprawka Holma na 6 testów (α = 5%), osobno w historii.
- Do tego porównanie z „dryfem”: ile dałoby trzymanie tego samego instrumentu przez tyle samo dni (średni dzienny zwrot × dni).
- **Przewaga = w historii przechodzi Holma, średnia netto > dryf, i w sejfie średnia netto > 0.**
- Werdykt „nie da się rozstrzygnąć” z moc.py, gdy danych za mało.
- Oczekiwanie przed liczeniem: brak przewagi po kosztach, najgorzej reguła O (dużo krótkich transakcji).

Wynik zapisany w WYNIKI.md i rejestr.json bez względu na to, jaki wyjdzie.
