# Lista spółek bez błędu przeżywalności (pomysł 4; reguła zapisana 24.12.2026, przed liczeniem)

**Problem:** nasze testy na spółkach brały dzisiejsze duże spółki, czyli te, którym się udało. To zawyża wyniki.

**Dane:** skład S&P 500 na każdy dzień od 1996 (repozytorium fja05680/sp500, plik „S&P 500 Historical
Components.csv”, licencja MIT; kopia w sklad.csv). Grupa B = wszystkie spółki w indeksie na 30.12.2016, czyli na
początku naszego 10-letniego okna, bez wiedzy, które przetrwają. Ceny: Yahoo, 10 lat, dziennie, z dywidendami.

**Ograniczenie:** Yahoo nie podaje cen spółek wycofanych z giełdy (przejęcia, bankructwa). Liczymy, ile ich brakuje;
wynik grupy B jest więc nadal trochę zawyżony, ale dużo mniej niż „dzisiejsi zwycięzcy”.

**P1 (opis błędu):** średni zwrot 2017–2026 (kup i trzymaj) grupy A (60 spółek z testu skanera) a grupy B.
**P2 (powtórka S3):** reguła RSI(14) < 30 ze skaner/REGULA.md (te same parametry: wejście na otwarciu następnej
sesji, 20 sesji, wynik minus SPY, koszt 0,1%, ocena od 2021, przedział 95% z losowania miesięcy) na grupie B.
Zaliczona: średnia > 0 i przedział cały powyżej zera. Rozstrzyga, czy wynik S3 w USA był tylko błędem przeżywalności.
