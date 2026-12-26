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
