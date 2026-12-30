# Laboratorium na papierze: stan na 2026-12-30 18:00 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 1067, na zysk: 313, na stratę: 754; pozycji, które były na minusie i zamknęły się na plusie: 294.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 9 | 6 / 3 | +0.640% | -2,30…+3,58% | 0.43 | 67% | 6 | +146 USD, -89 PLN |
| H1 przecięcie średnich | 115 | 28 / 87 | -2.970% | -5,21…-0,73% | -2.6 | <1% | 28 | -3498 USD, +83 PLN |
| H2 RSI odbicie | 67 | 14 / 53 | -8.064% | -11,93…-4,20% | -4.09 | <1% | 14 | -2065 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 240 | 79 / 161 | +0.205% | -2,14…+2,55% | 0.17 | 57% | 72 | -3326 USD, -48 EUR, +3866 PLN |
| H4 kup i sprzedaj naraz | 494 | 143 / 351 | -2.142% | -4,59…+0,31% | -1.71 | 4% | 131 | -14105 USD, -897 EUR, +4419 PLN |
| H5 powrót do średniej | 142 | 43 / 99 | -5.175% | -7,23…-3,12% | -4.94 | <1% | 43 | -3696 USD, -732 EUR, -2919 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 424 | 152 / 272 | -0.274% | -0,38…-0,17% | -5.15 | <1% | 144 | -946 USD, -48 EUR, -166 PLN |
| kupno | 219 | 36 / 183 | -1.268% | -1,42…-1,12% | -16.73 | <1% | 32 | -2732 USD, -110 EUR, +66 PLN |
| opcja | 424 | 125 / 299 | -5.251% | -8,58…-1,92% | -3.09 | <1% | 118 | -22866 USD, -2921 EUR, +3522 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 11 | 4 / 7 | +0.001% | -0,12…+0,12% | 0.01 | 50% | 0 | +0 EUR |
| ETF USA | 16 | 1 / 15 | -0.465% | -0,59…-0,33% | -6.97 | <1% | 0 | -74 USD |
| akcje USA | 19 | 4 / 15 | -0.320% | -0,63…-0,01% | -2.0 | 2% | 1 | -61 USD |
| krypto | 140 | 40 / 100 | -0.605% | -0,77…-0,44% | -7.3 | <1% | 14 | -847 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 57 | 9 / 48 | -5.401% | -8,01…-2,79% | -4.06 | <1% | 5 | -3079 EUR |
| ETF USA | 76 | 15 / 61 | -4.861% | -8,02…-1,70% | -3.01 | <1% | 15 | -3695 USD |
| GPW | 177 | 73 / 104 | +1.934% | -5,35…+9,21% | 0.52 | 70% | 61 | +3422 PLN |
| akcje USA | 91 | 21 / 70 | -5.192% | -8,14…-2,24% | -3.45 | <1% | 21 | -4725 USD |
| krypto | 666 | 195 / 471 | -2.721% | -3,38…-2,06% | -8.09 | <1% | 192 | -18125 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 205 | 86 / 119 | -0.081% | -0,24…+0,08% | -1.01 | 16% | 84 | +184 USD, -57 EUR, -294 PLN |
| CFD · wzrost | 219 | 66 / 153 | -0.453% | -0,59…-0,32% | -6.67 | <1% | 60 | -1131 USD, +9 EUR, +128 PLN |
| kupno · wzrost | 219 | 36 / 183 | -1.268% | -1,42…-1,12% | -16.73 | <1% | 32 | -2732 USD, -110 EUR, +66 PLN |
| opcja · spadek | 205 | 69 / 136 | -7.413% | -10,22…-4,60% | -5.17 | <1% | 68 | -2392 USD, -2809 EUR, -9996 PLN |
| opcja · wzrost | 219 | 56 / 163 | -3.228% | -9,11…+2,65% | -1.08 | 14% | 50 | -20474 USD, -112 EUR, +13517 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 1 / 3 | -2.221% | -5,43…+0,99% | -1.36 | 9% | 1 | -89 PLN |
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +5.524% | – | – | – | 2 | +110 USD |
| D3 RSI(2) skrajny · krypto | 3 | 3 / 0 | +1.198% | -0,21…+2,61% | 1.67 | 95% | 3 | +36 USD |
| H1 przecięcie średnich · ETF USA | 13 | 4 / 9 | -1.172% | -11,51…+9,17% | -0.22 | 41% | 4 | -152 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 4 | 2 / 2 | -1.011% | -26,41…+24,39% | -0.08 | 47% | 2 | -40 USD |
| H1 przecięcie średnich · krypto | 93 | 19 / 74 | -3.554% | -5,64…-1,47% | -3.34 | <1% | 19 | -3306 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · ETF USA | 6 | 0 / 6 | -10.910% | -23,35…+1,53% | -1.72 | 4% | 0 | -655 USD |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 6 | 2 / 4 | -7.729% | -18,88…+3,42% | -1.36 | 9% | 2 | -464 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.506% | -6,70…-0,31% | -2.15 | 2% | 9 | -947 USD |
| H3 wybicie 20 świec · ETF Europa | 24 | 6 / 18 | -0.199% | -1,79…+1,39% | -0.25 | 40% | 2 | -48 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 56 | 30 / 26 | +6.903% | -2,44…+16,25% | 1.45 | 93% | 27 | +3866 PLN |
| H3 wybicie 20 świec · akcje USA | 16 | 4 / 12 | -1.331% | -6,88…+4,22% | -0.47 | 32% | 4 | -213 USD |
| H3 wybicie 20 świec · krypto | 138 | 37 / 101 | -2.278% | -3,36…-1,19% | -4.11 | <1% | 37 | -3143 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 45 | 9 / 36 | -5.074% | -8,74…-1,40% | -2.71 | <1% | 9 | -2283 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.972% | -9,30…+21,24% | 0.77 | 78% | 24 | +4419 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 52 | 10 / 42 | -6.048% | -10,03…-2,06% | -2.97 | <1% | 10 | -3145 USD |
| H4 kup i sprzedaj naraz · krypto | 308 | 88 / 220 | -2.817% | -3,87…-1,77% | -5.26 | <1% | 85 | -8677 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 6 | 0 / 6 | -10.572% | -22,70…+1,55% | -1.71 | 4% | 0 | -634 USD |
| H5 powrót do średniej · GPW | 22 | 3 / 19 | -13.270% | -22,25…-4,29% | -2.9 | <1% | 3 | -2919 PLN |
| H5 powrót do średniej · akcje USA | 11 | 1 / 10 | -8.849% | -16,91…-0,79% | -2.15 | 2% | 1 | -973 USD |
| H5 powrót do średniej · krypto | 97 | 39 / 58 | -2.153% | -3,65…-0,66% | -2.83 | <1% | 39 | -2088 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 66 | 23 / 43 | +8.648% | -9,99…+27,29% | 0.91 | 82% | 20 | -664 USD, +6372 PLN |
| panika | 196 | 46 / 150 | -4.135% | -5,40…-2,87% | -6.42 | <1% | 41 | -4121 USD, -3079 EUR, -906 PLN |
| trend spadkowy | 751 | 232 / 519 | -2.689% | -3,51…-1,87% | -6.42 | <1% | 221 | -19826 USD, -371 PLN |
| trend wzrostowy | 54 | 12 / 42 | -6.676% | -10,64…-2,71% | -3.3 | <1% | 12 | -1933 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 7 | 6 / 1 | +1.850% | -1,06…+4,76% | 1.24 | 89% | 6 | +146 USD, -17 PLN |
| H1 przecięcie średnich · boczny | 2 | 0 / 2 | -10.237% | – | – | – | 0 | -205 USD |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.171% | -7,88…+1,54% | -1.32 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 92 | 21 / 71 | -2.860% | -5,33…-0,39% | -2.27 | 1% | 21 | -2714 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 4 | 2 / 2 | -1.011% | -26,41…+24,39% | -0.08 | 47% | 2 | -40 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.883% | -16,67…-5,10% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 46 | 11 / 35 | -7.021% | -10,50…-3,54% | -3.96 | <1% | 11 | -1801 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 21 | 9 / 12 | +12.666% | -11,18…+36,52% | 1.04 | 85% | 9 | +2660 PLN |
| H3 wybicie 20 świec · panika | 56 | 11 / 45 | -2.036% | -3,65…-0,42% | -2.47 | <1% | 7 | -566 USD, -48 EUR, -526 PLN |
| H3 wybicie 20 świec · trend spadkowy | 154 | 57 / 97 | -0.538% | -1,96…+0,88% | -0.74 | 23% | 54 | -2698 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 9 | 2 / 7 | -2.218% | -11,60…+7,17% | -0.46 | 32% | 2 | -62 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 31 | 10 / 21 | +15.578% | -19,73…+50,88% | 0.86 | 81% | 7 | -460 USD, +5289 PLN |
| H4 kup i sprzedaj naraz · panika | 88 | 25 / 63 | -4.030% | -5,95…-2,11% | -4.12 | <1% | 24 | -2479 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 342 | 102 / 240 | -2.578% | -3,90…-1,26% | -3.83 | <1% | 94 | -9653 USD, +835 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 33 | 6 / 27 | -9.238% | -14,29…-4,18% | -3.58 | <1% | 6 | -1514 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 20 | 5 / 15 | -6.236% | -10,72…-1,75% | -2.72 | <1% | 5 | -305 USD, -732 EUR, -210 PLN |
| H5 powrót do średniej · trend spadkowy | 110 | 35 / 75 | -4.382% | -6,32…-2,45% | -4.44 | <1% | 35 | -3108 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 6 | 1 / 5 | -4.723% | -11,96…+2,52% | -1.28 | 10% | 1 | -283 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 104 | 0 / 104 | -5.441% | -6,71…-4,17% | -8.39 | <1% | 0 | -4378 USD, -643 EUR, -638 PLN |
| koszty | 127 | 0 / 127 | -2.128% | -2,60…-1,65% | -8.74 | <1% | 0 | -2121 USD, -348 EUR, -233 PLN |
| stop | 504 | 0 / 504 | -9.551% | -10,62…-8,48% | -17.48 | <1% | 0 | -32599 USD, -2369 EUR, -13168 PLN |
| sygnał | 19 | 0 / 19 | -5.880% | -8,86…-2,90% | -3.86 | <1% | 0 | -924 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 91 | 21 / 70 | -5.192% | -8,14…-2,24% | -3.45 | <1% | 21 | -4725 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 40 | +0.122 pkt % | 0.4 | nie |
| H1 przecięcie średnich | kupno | 17 | -0.367 pkt % | -1.05 | nie |
| H1 przecięcie średnich | opcja | 40 | +1.347 pkt % | 0.41 | nie |
| H2 RSI odbicie | CFD | 21 | +0.056 pkt % | 0.22 | nie |
| H2 RSI odbicie | kupno | 11 | -0.292 pkt % | -0.74 | nie |
| H2 RSI odbicie | opcja | 21 | +1.892 pkt % | 0.41 | nie |
| H3 wybicie 20 świec | CFD | 82 | +0.119 pkt % | 0.98 | nie |
| H3 wybicie 20 świec | kupno | 47 | -0.006 pkt % | -0.04 | nie |
| H3 wybicie 20 świec | opcja | 82 | +6.510 pkt % | 1.72 | nie |
| H4 kup i sprzedaj naraz | CFD | 163 | +0.155 pkt % | 1.33 | nie |
| H4 kup i sprzedaj naraz | kupno | 90 | +0.045 pkt % | 0.33 | nie |
| H4 kup i sprzedaj naraz | opcja | 163 | +3.588 pkt % | 1.36 | nie |
| H5 powrót do średniej | CFD | 49 | +0.081 pkt % | 0.41 | nie |
| H5 powrót do średniej | kupno | 24 | -0.331 pkt % | -1.26 | nie |
| H5 powrót do średniej | opcja | 49 | +0.767 pkt % | 0.37 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
- D3 RSI(2) skrajny | opcja: **bez znaczenia**
- H1 przecięcie średnich | CFD: **bez znaczenia**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H2 RSI odbicie | CFD: **zaszkodził**
- H2 RSI odbicie | kupno: **zaszkodził**
- H2 RSI odbicie | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | kupno: **zaszkodził**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **zaszkodził**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 48354.8008 | -3.22% (-32 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48354.8008 | -3.44% (-34 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48354.8008 | +2.60% (+26 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1556.6801 | -2.15% (-22 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1556.6801 | -2.37% (-24 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1556.6801 | +1.53% (+15 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.83 | -4.23% (-42 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.83 | -4.45% (-44 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.83 | +3.61% (+36 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7427 | -9.43% (-94 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7427 | -9.65% (-96 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7427 | +8.81% (+88 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 454.86 | -2.89% (-29 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 454.86 | -3.11% (-31 USD) |
| BNB-USD | CFD | spadek | 467.44 | 454.86 | +2.27% (+23 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.046 | -8.70% (-87 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.046 | -8.92% (-89 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.046 | +8.08% (+81 USD) |
| AAPL | kupno | wzrost | 346.89 | 340.015 | -2.08% (-21 USD) |
| AAPL | CFD | wzrost | 346.89 | 340.015 | -2.13% (-21 USD) |
| AAPL | CFD | spadek | 346.89 | 340.015 | +1.83% (+18 USD) |
| MSFT | kupno | wzrost | 465.9225 | 462.86 | -0.76% (-8 USD) |
| MSFT | CFD | wzrost | 465.9225 | 462.86 | -0.81% (-8 USD) |
| MSFT | CFD | spadek | 465.9225 | 462.86 | +0.51% (+5 USD) |
| NVDA | kupno | wzrost | 137.878 | 137.0 | -0.74% (-7 USD) |
| NVDA | CFD | wzrost | 137.878 | 137.0 | -0.79% (-8 USD) |
| NVDA | CFD | spadek | 137.878 | 137.0 | +0.48% (+5 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.19 | +0.27% (+3 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.19 | +0.22% (+2 USD) |
| AMZN | CFD | spadek | 272.18 | 273.19 | -0.52% (-5 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.46 | -1.24% (-12 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.46 | -1.30% (-13 USD) |
| TSLA | CFD | spadek | 388.907 | 384.46 | +0.99% (+10 USD) |
| META | kupno | wzrost | 726.67 | 705.99 | -2.95% (-29 USD) |
| META | CFD | wzrost | 726.67 | 705.99 | -3.00% (-30 USD) |
| META | CFD | spadek | 726.67 | 705.99 | +2.69% (+27 USD) |
| JPM | kupno | wzrost | 310.37 | 308.67 | -0.65% (-6 USD) |
| JPM | CFD | wzrost | 310.37 | 308.67 | -0.70% (-7 USD) |
| JPM | CFD | spadek | 310.37 | 308.67 | +0.40% (+4 USD) |
| XOM | kupno | wzrost | 161.3 | 162.02 | +0.35% (+3 USD) |
| XOM | CFD | wzrost | 161.3 | 162.02 | +0.29% (+3 USD) |
| XOM | CFD | spadek | 161.3 | 162.02 | -0.60% (-6 USD) |
| SPY | kupno | wzrost | 736.55 | 731.535 | -0.78% (-8 USD) |
| SPY | CFD | wzrost | 736.55 | 731.535 | -0.79% (-8 USD) |
| SPY | CFD | spadek | 736.55 | 731.535 | +0.57% (+6 USD) |
| QQQ | kupno | wzrost | 676.042 | 671.26 | -0.81% (-8 USD) |
| QQQ | CFD | wzrost | 676.042 | 671.26 | -0.82% (-8 USD) |
| QQQ | CFD | spadek | 676.042 | 671.26 | +0.60% (+6 USD) |
| IWM | kupno | wzrost | 267.23 | 262.64 | -1.82% (-18 USD) |
| IWM | CFD | wzrost | 267.23 | 262.64 | -1.83% (-18 USD) |
| IWM | CFD | spadek | 267.23 | 262.64 | +1.61% (+16 USD) |
| GLD | kupno | wzrost | 328.95 | 321.98 | -2.22% (-22 USD) |
| GLD | CFD | wzrost | 328.95 | 321.98 | -2.23% (-22 USD) |
| GLD | CFD | spadek | 328.95 | 321.98 | +2.01% (+20 USD) |
| TLT | kupno | wzrost | 79.748 | 79.3201 | -0.64% (-6 USD) |
| TLT | CFD | wzrost | 79.748 | 79.3201 | -0.65% (-6 USD) |
| TLT | CFD | spadek | 79.748 | 79.3201 | +0.42% (+4 USD) |
| EEM | kupno | wzrost | 56.26 | 56.445 | +0.23% (+2 USD) |
| EEM | CFD | wzrost | 56.26 | 56.445 | +0.22% (+2 USD) |
| EEM | CFD | spadek | 56.26 | 56.445 | -0.44% (-4 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 173.14 | +1.02% (+10 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 173.14 | +1.06% (+11 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 173.14 | -1.37% (-14 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.385 | +0.81% (+8 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.385 | +0.86% (+9 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.385 | -1.17% (-12 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 755.94 | +0.79% (+8 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 755.94 | +0.83% (+8 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 755.94 | -1.14% (-11 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.3 | +2.74% (+27 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.3 | +2.88% (+29 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.3 | -3.40% (-34 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 131.42 | +4.52% (+45 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 131.42 | +4.66% (+47 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 131.42 | -5.18% (-52 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.8 | +1.38% (+14 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.8 | +1.52% (+15 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.8 | -2.03% (-20 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.1 | +1.76% (+18 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.1 | +1.90% (+19 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.1 | -2.42% (-24 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 304.8 | -1.89% (-19 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 304.8 | -1.75% (-17 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 304.8 | +1.23% (+12 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 75.65 | -0.07% (-1 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 75.65 | +0.07% (+1 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 75.65 | -0.59% (-6 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32920.0 | +1.08% (+11 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32920.0 | +1.22% (+12 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32920.0 | -1.74% (-17 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.55 | +0.16% (+2 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.55 | +0.30% (+3 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.55 | -0.82% (-8 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.78 | +2.11% (+21 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.78 | +2.25% (+23 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.78 | -2.77% (-28 PLN) |
- Suma długich w USD: -532
- Suma długich w EUR: +17
- Suma długich w PLN: +71

To nie jest porada inwestycyjna.