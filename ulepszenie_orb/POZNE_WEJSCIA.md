# Reguła do sprawdzenia na NOWYCH danych: tylko późniejsze wejścia (zapisane 23.12.2026)

Skąd pomysł: w danych 25.09–22.12.2026 wejścia ORB do 9:55 w Nowym Jorku wypadły średnio −0,13R,
a późniejsze +0,05R. To zauważone po fakcie, więc samo w sobie nic nie dowodzi. Dlatego regułę zapisuję teraz,
a oceniam WYŁĄCZNIE na sesjach od 24.12.2026, których nikt jeszcze nie widział (data-5m/).

## Reguła
- ORB jak w bocie (zakres 15 min, stop w środku zakresu, cel 2R, zamknięcie 15:55), 20 spółek z listy bota,
  ale bez wejść, gdy świeca wybicia kończy się przed 10:00 w Nowym Jorku (16:00 w Polsce).
- Porównanie: ta sama reguła ze wszystkimi wejściami (obecny bot). Koszt 0,02% na stronę, wynik w R.

## Kiedy i jak oceniamy
- Gdy w data-5m/ będzie co najmniej 60 sesji od 24.12.2026 (ok. koniec marca 2027). Do tego czasu werdykt
  miesięczny tylko pokazuje bieżący wynik.
- Zaliczone, gdy: średni wynik „późnych wejść” > 0 z dolną granicą 95% przedziału (bootstrap po dniach) > 0
  ORAZ jest wyższy niż wynik wszystkich wejść.
- Zaliczona reguła może wejść do bota tylko jako papierowy sygnał; reguły werdyktu z DECYZJA.md się nie zmieniają.
