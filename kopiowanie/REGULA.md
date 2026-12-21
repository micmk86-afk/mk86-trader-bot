# Test: kopiowanie portfeli znanych inwestorów z raportów 13F (zapisane 21.12.2026, przed wynikami)

Źródło: raporty 13F-HR w SEC (data.sec.gov, www.sec.gov), od 2014 roku do dziś. Korekty (13F-HR/A) pomijane.

Inwestorzy: Berkshire Hathaway (Buffett), Fundacja Gatesa, Pershing Square (Ackman), Scion (Burry),
Duquesne (Druckenmiller), Appaloosa (Tepper), Himalaya (Li Lu), Baupost (Klarman), Soros Fund Management,
Bridgewater (Dalio). Plus strategia „konsensus”: po równo spółki, które w danym kwartale ma co najmniej 3 z nich.

## Portfel
- Tylko akcje i ETF-y (bez opcji put/call), wagi według wartości z raportu.
- Brane są największe pozycje, aż pokryją 90% wartości (najwyżej 40 pozycji); wagi skalowane do 100%.
- Kupno po cenie zamknięcia pierwszej sesji po dniu złożenia raportu (raport jest jawny dopiero wtedy).
- Trzymanie do pierwszej sesji po złożeniu kolejnego raportu, wtedy wymiana na nowy skład.
- Spółka bez notowań w Yahoo (np. wycofana z giełdy) wypada, reszta wag jest przeskalowana.
  Kwartał pomijany, jeśli notowania obejmują mniej niż 70% wartości.

## Koszty i porównanie
- Konto USD: 0,2% na kwartał. XTB z PLN: dodatkowo 1% na kwartał (przewalutowanie przy wymianie).
- Porównanie z SPY (z dywidendami) w tych samych dniach.

## Werdykt dla każdej strategii
- „Daje zysk”, jeśli średnia kwartalna nadwyżka nad SPY po kosztach (konto USD) ma dolną granicę 95% przedziału
  (bootstrap kwartałów) powyżej zera i jest dodatnia w obu połowach okresu (2014–2019 oraz 2020–2026).
- Testujemy 11 strategii naraz, więc jedna z nich może przejść przypadkiem. Strategia, która przejdzie, trafia
  do projektu jako papierowy sygnał (bez prawdziwych pieniędzy), a nie jako zalecenie.
