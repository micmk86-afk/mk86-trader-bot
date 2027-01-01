# Dlaczego debiuty padają albo zarabiają – wyniki (1.01.2027)

Reguła: REGULA.md (commit 4c368cb, przed liczeniem). Zgłoszenia SEC dla 726 debiutów z USA 2022–2026; do testu 562
(co najmniej 300 sesji). Sejf otwarty raz. Informacja, nie porada inwestycyjna.

## Testy: zdarzenie w 1. roku → wynik od 2. roku do dziś wobec S&P 500
| Zdarzenie w 1. roku | Spółek ze zdarzeniem | Potem (średnio) | Bez zdarzenia | Różnica | t | Wynik |
|---|---|---|---|---|---|---|
| **R – nowa emisja akcji** | 263 | −68% | −40% | −28 pkt | −2,98 | **przechodzi** |
| O – spóźniony raport | 156 | −69% | −47% | −22 pkt | −2,01 | nie przechodzi (kierunek ten sam) |
| **G – ostrzeżenie giełdy** | 69 | −96% | −47% | −49 pkt | −3,63 | **przechodzi** |

Uwaga: nawet spółki **bez** złych zdarzeń wypadały średnio o 40–47 pkt gorzej od S&P 500 – brak złych wiadomości nie
robi z debiutu dobrej inwestycji, a tylko zmniejsza ryzyko katastrofy.

## Czym różnią się przegrani od zwycięzców (zdarzenia w całym okresie)
| Grupa | Spółek | Z emisją | Średnio emisji | Spóźniony raport | Ostrzeżenie giełdy |
|---|---|---|---|---|---|
| Przegrani (≤ −90%) | 286 | 94% | **9,2** | 53% | 34% |
| Środek | 280 | 55% | 2,9 | 20% | 11% |
| Zwycięzcy (> 0%) | 160 | 64% | 3,5 | 11% | 4% |

- **Dlaczego padły:** seria emisji (typowo 9 – spółka żyje ze sprzedawania nowych akcji, kurs rozwadnia się do zera;
  rekord: Rubico 91 zgłoszeń emisyjnych), spóźnione raporty, ostrzeżenia giełdy (cena < 1 USD), a potem scalenia akcji.
  Przegrani z listy 10 najgorszych: wszyscy −100%, prawie wszyscy to bardzo małe spółki z wieloma emisjami.
- **Dlaczego zyskały:** zwycięzcy też emitują akcje (64%), ale rzadziej i zwykle **po** wzroście (zbierają pieniądze
  na rozwój, np. Belite Bio, BrightSpring). Motor wzrostu to wynik biznesu lub badania: popyt AI (Sandisk, Credo,
  Constellation Energy), wynik badania leku (Abivax, Belite Bio); do tego kilka mikrospółek z niewyjaśnionymi skokami
  (RAJAF, MGRT, BUUU – brak emisji, ale i brak treści w zgłoszeniach).
- **Porównanie z innymi spółkami:** zwycięzcy prawie nie mieli ostrzeżeń giełdy (4%) ani spóźnionych raportów (11%);
  przegrani – kilka razy częściej.

## Co z tego wynika dla systemu
- Dwa sygnały przeszły test i stały się ostrzeżeniami w bocie (`wiadomosci.py`, /wiadomosci TICKER): **R – emisje**
  i **G – ostrzeżenia giełdy** z ostatnich 12 miesięcy. Spóźnione raporty i upadłość pokazywane jako informacja.
- Nagłówki Yahoo: tylko opis (oznaczone ⚠️/✅ słowami kluczowymi); brak historii, więc bez testu.
- Te sygnały pomagają **unikać strat**, nie wskazują zysków: spółka bez złych zdarzeń nadal średnio przegrywała z indeksem.
