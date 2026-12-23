# Wyniki: ORB na spółkach „w grze” (23.12.2026, reguły w REGULA.md zapisane przed testem)

Dane: 47 sesji z pomiarami (15.10–22.12.2026, po 14 sesjach rozgrzewki), 233 spółki. Wynik w R po kosztach.

| Wariant | Transakcje | Trafienia | Średnio, koszt 0,02% (95% przedział) | Połowy | Koszt 0,2% | Werdykt |
|---|---|---|---|---|---|---|
| P spółki w grze, kierunek 1. świecy, do 15:55 | 938 | 15% | −0,101R [−0,343; +0,141] | −0,142 / −0,062 | −1,157R | nie przechodzi |
| A obecna reguła bota, lista 20 spółek | 505 | 41% | −0,046R [−0,197; +0,101] | −0,109 / +0,020 | −0,491R | (porównanie) |
| B obecna reguła na spółkach w grze | 491 | 40% | −0,074R [−0,230; +0,084] | −0,078 / −0,070 | −0,413R | nie przechodzi |
| C obecna reguła, lista, wyjście 15:55 | 505 | 40% | −0,091R [−0,260; +0,073] | −0,154 / −0,025 | −0,535R | (informacyjnie) |

- Ani wybór spółek z dużym porannym obrotem, ani wyjście na koniec dnia nie poprawiły wyniku na tych danych.
- To tylko 47 sesji, więc przedziały są szerokie: test nie wyklucza małej przewagi, ale też jej nie pokazuje.
  Ocenę można powtórzyć, gdy data-5m/ zbierze więcej sesji (np. za 3–6 miesięcy), na danych, których ten test nie widział.
- Przy prowizji 0,2% na stronę każdy wariant traci wyraźnie: dla gry dziennej koszt jest ważniejszy niż reguła wejścia.

Nic nie zmienia się w bocie.

## B2–B7: filtry i warianty ORB (23.12.2026, `filtry.py`, 61 sesji, 257 spółek, koszt 0,02% za stronę)
Przedziały ufności z losowania całych dni. Baza: −0,056R na transakcję.

| Pomysł | Dni | Średnio | 95% CI | Werdykt |
|---|---|---|---|---|
| B2 tylko gdy SPY > średnia 20 sesji | 20 | +0,015R | [−0,138; +0,165] | odpada (niepewne) |
| B3 tylko gdy VIX < 20 | 38 | −0,069R | [−0,172; +0,036] | odpada |
| B4 spółki z dobrą historią (wybór w 1. połowie, ocena w 2.) | 31 | −0,096R | [−0,279; +0,074] | odpada: dobra przeszłość nie przeszła na przyszłość |
| B5 bez dni CPI/Fed/rynku pracy | 10 | +0,084R | [−0,270; +0,359] | odpada (za mało dni) |
| B6 wyjście po 60 minutach | 61 | −0,058R | [−0,130; +0,015] | odpada |
| B7 gra na spadek (przebicie dołem) | 61 | +0,037R | [−0,116; +0,186] | odpada (niepewne; w XTB tylko przez CFD) |

Uwaga do własnej metody: przy losowaniu pojedynczych transakcji B5 i B7 wyglądały na „przechodzące”
(CI powyżej zera). Po losowaniu całych dni pewność znika — wszystkie spółki jednego dnia zależą od rynku.
B2 i B7 mają dodatnią średnią: sprawdzimy je ponownie na nowych sesjach (`--od=2026-12-24`, po 60 sesjach).
