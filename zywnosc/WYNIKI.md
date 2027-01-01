# Sezonowość żywności – wyniki (1.01.2027)

Reguła: REGULA.md (commit 630ddbe, przed liczeniem). Dane miesięczne Yahoo 2006–2023 (historia) i 2024–2026 (sejf, otwarty raz).
Informacja, nie porada inwestycyjna.

## Średni zwrot w danym miesiącu, historia 2006–2023 (%)
| Co | sty | lut | mar | kwi | maj | cze | lip | sie | wrz | paź | lis | gru |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pszenica | -1.4 | +1.6 | -1.6 | +0.5 | +1.6 | +3.5 | +3.2 | -3.5 | +2.0 | -0.1 | -1.0 | +4.8 |
| pszenica twarda | -0.1 | +3.0 | -2.4 | +2.0 | +1.1 | +1.9 | +1.6 | -2.9 | +1.6 | -0.2 | -0.9 | +2.4 |
| kukurydza | +1.9 | +3.0 | +0.1 | +5.6 | +0.8 | -0.6 | -6.9 | -1.2 | +1.3 | +4.0 | -3.7 | +6.3 |
| soja | +2.1 | +4.3 | -1.1 | +3.5 | -0.6 | +4.0 | -2.8 | -3.4 | -5.0 | +2.2 | +0.0 | +3.0 |
| ryż | +1.0 | -0.6 | +1.4 | +1.3 | +1.3 | -1.4 | +2.6 | +2.2 | +0.5 | -0.8 | +1.2 | +0.0 |
| owies | -1.6 | +1.7 | -2.4 | +1.4 | +1.3 | +7.1 | -4.4 | -2.0 | +2.3 | +4.2 | -2.5 | +2.1 |
| bydło (krowy) | -1.1 | +2.1 | -1.7 | +1.0 | -3.4 | +0.0 | -0.1 | +0.5 | +0.7 | +1.6 | +2.1 | +2.5 |
| młode bydło | -2.3 | +0.6 | +1.1 | +0.5 | +5.6 | +1.1 | +0.9 | -1.5 | -0.9 | -0.7 | +0.6 | +0.5 |
| świnie | +0.8 | +7.0 | +1.4 | +9.6 | +3.7 | -0.9 | +1.7 | -14.0 | +2.9 | -8.7 | +1.3 | +5.6 |
| kurczak (Tyson, zastępczo) | +1.1 | +2.8 | +3.6 | +3.6 | +1.0 | -2.0 | -1.6 | +2.0 | -2.5 | -2.4 | +2.7 | +4.2 |
| ETF koszyk rolny | +0.1 | +1.2 | -1.9 | +1.1 | -0.4 | +0.5 | -0.6 | -0.2 | -1.1 | +0.3 | -0.1 | +1.5 |
| ETF pszenica | -1.4 | -0.6 | +0.9 | +0.6 | -1.2 | +0.4 | -1.6 | -3.5 | -0.3 | +1.1 | -2.4 | -0.4 |
| ETF kukurydza | +1.3 | +0.4 | -0.2 | +1.8 | -1.3 | -1.6 | -1.0 | +0.2 | -1.5 | +3.2 | -2.5 | +1.5 |
| ETF soja | +0.4 | +1.9 | -0.0 | +1.3 | -1.6 | +1.6 | -0.9 | -0.8 | -1.6 | +1.5 | +0.1 | +1.0 |
| ETF spółki rolne | +0.3 | +1.4 | +0.2 | +1.9 | +0.1 | -0.9 | +2.2 | -0.6 | -3.4 | +0.5 | +1.7 | +3.0 |
## Wyniki testów
- **Test 1 (180 par instrument × miesiąc, Holm):** istotna tylko jedna – **świnie w sierpniu: −14% średnio, 12 z 13 lat na minusie**
  (t = −6,35). To najpewniej efekt zmiany serii kontraktu (letni kontrakt → tańszy październikowy), a nie spadek ceny,
  który da się zarobić: posiadacz jednego kontraktu tego skoku nie dostaje. Nie traktować jako sygnału.
- **Test 2 (czy wzorzec powtarza się w 2024–2026):** „dobre” miesiące z historii były lepsze od „złych” w **49%** par – rzut monetą.
  Wyjątki (świnie 100%, kurczak/Tyson 74%, kukurydza 73%) na małej liczbie par i częściowo przez ten sam efekt serii.
- **Test 3 (ETF tylko w 3 najlepszych miesiącach, koszt 0,6%/str.):** w historii czasem lepiej niż trzymanie (CORN +38% vs −22%),
  ale w sejfie **gorzej we wszystkich 4 ETF-ach** (DBA −7,5% vs +32%, WEAT −10% vs −33%, CORN −17% vs −22%, SOYB −24% vs −2%).
- Kontrakty ciągłe pokazują wyraźne „dobre miesiące”, ETF-y na te same zboża prawie żadnych – różnicę zjada koszt rolowania.
  Długoterminowo ETF pszenicy stracił 74% (2011–2023), koszyk rolny 14%.

## Wniosek
Kalendarz sezonowy żywności wygląda przekonująco w tabeli, ale nie przeszedł sprawdzenia na nowych danych i nie daje zysku po kosztach.
Żyto i mąka nie są notowane; mąka i chleb idą za pszenicą z opóźnieniem, żyto – za pszenicą i pogodą w Europie.

## Test 4 – „kup po najgorszym miesiącu, sprzedaj po najlepszym” (dopisek przed liczeniem)
| Okres | Transakcji | Średnio na transakcję | Zyskownych |
|---|---|---|---|
| Historia 2006–2023 (z niej wybrano miesiące – optymistycznie) | 132 | +2,7% | 58% |
| **Sejf 2024–2026 (uczciwy sprawdzian)** | **22** | **+0,2%** | **45%** |
Po kosztach (0,6% za stronę) na nowych danych prawie zero i mniej niż połowa transakcji na plusie. Pokazywane w /sezon jako informacja.
