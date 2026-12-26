# Krach giełdowy: kiedy kupić, ile czekać, czy da się zarobić na spadku (reguły zapisane 26.12.2026, przed liczeniem)
Dane: SPY 1993–2026 (dzienne, skorygowane, Yahoo), WIG 1991–2026 (miesięczne, gpw/wig_miesieczny.json), ACWI 2008–2026.
**K1. Ile czekać po spadku:** dla każdego dnia, w którym indeks po raz pierwszy w danej bessie spada o 10/20/30/40% od szczytu:
ile dni do powrotu do szczytu i do połowy odrobienia (mediana, najdłużej). To liczby do informacji „czekaj” w bocie.
**K2. Kupno po spadku:** kup w dniu pierwszego spadku o 20/30/40% od szczytu, trzymaj 1/2/3 lata. Porównanie z kupnem w losowym dniu
(ten sam okres trzymania, cały zakres danych). Zaliczony próg, gdy średnia przewaga > 0 we wszystkich 3 okresach na SPY i na WIG.
Uwaga z góry: bess jest mało (SPY ok. 3–6 przy danym progu), więc to opis, nie dowód.
**K3. Zarabianie na spadku (CFD na spadek):** wejście, gdy cena zamyka się poniżej SMA200 i spada o 10% od szczytu; wyjście, gdy wraca nad
SMA200; koszt finansowania 5% rocznie od pozycji + 0,1% na stronę. Zaliczony, gdy suma po kosztach > 0 na SPY i na WIG (miesięcznie: SMA10).
**K4. Czekanie na zysk po otwarciu pozycji (kupno indeksu w dowolnym dniu):** po ilu dniach wynik jest > 0 z prawdopodobieństwem 50/75/90%
(SPY, ACWI w zł, WIG). Liczby do bota.

## Dopisek (26.12.2026, 08:25 UTC, przed liczeniem): sygnały kupna i sprzedaży w krachu
**K5. Kupno przy panice (VIX):** kup SPY w pierwszym dniu, gdy VIX zamyka się > 30 (potem przerwa 60 sesji), trzymaj 1 rok. Porównanie z losowym dniem.
Zaliczony, gdy średnia przewaga > 0 i co najmniej 70% takich kupień na plus po roku.
**K6. Sprzedaż przed krachem (SMA200):** trzymaj SPY, gdy cena > SMA200, inaczej gotówka (oprocentowanie 0%, koszt 0,1% na zmianę). 1994–2026.
Zaliczony, gdy największy spadek jest mniejszy niż przy trzymaniu i zysk roczny nie niższy o więcej niż 1 pkt. Osobno 1994–2010 i 2010–2026.

## Dopisek 2 (26.12.2026, 08:25 UTC, przed liczeniem): czy da się przewidzieć krach?
**K7. Odwrócona krzywa (rentowność 10-latek USA ^TNX < 13-tygodniowych bonów ^IRX, średnia z 20 sesji):** szansa, że w ciągu 24 miesięcy od pierwszego
dnia odwrócenia SPY spadnie o ≥ 20% od szczytu, a ta sama szansa liczona od dowolnego dnia. Opis (epizodów jest kilka), nie dowód; przydatny sygnał,
gdy szansa po odwróceniu ≥ 2× szansa bazowa. Uwaga z góry: nawet trafny sygnał nie mówi, KIEDY w ciągu 2 lat.
