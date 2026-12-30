# Laboratorium na papierze: stan na 2026-12-30 18:51 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 1082, na zysk: 319, na stratę: 763; pozycji, które były na minusie i zamknęły się na plusie: 300.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 9 | 6 / 3 | +0.841% | -2,12…+3,81% | 0.56 | 71% | 6 | +165 USD, -89 PLN |
| H1 przecięcie średnich | 115 | 28 / 87 | -2.970% | -5,21…-0,73% | -2.6 | <1% | 28 | -3498 USD, +83 PLN |
| H2 RSI odbicie | 67 | 14 / 53 | -8.064% | -11,93…-4,20% | -4.09 | <1% | 14 | -2065 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 243 | 79 / 164 | +0.079% | -2,25…+2,40% | 0.07 | 53% | 72 | -3625 USD, -48 EUR, +3866 PLN |
| H4 kup i sprzedaj naraz | 503 | 149 / 354 | -2.020% | -4,43…+0,40% | -1.64 | 5% | 137 | -13684 USD, -897 EUR, +4419 PLN |
| H5 powrót do średniej | 145 | 43 / 102 | -5.196% | -7,21…-3,18% | -5.05 | <1% | 43 | -3882 USD, -732 EUR, -2919 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 430 | 155 / 275 | -0.269% | -0,37…-0,17% | -5.1 | <1% | 147 | -942 USD, -48 EUR, -166 PLN |
| kupno | 222 | 36 / 186 | -1.273% | -1,42…-1,13% | -16.98 | <1% | 32 | -2783 USD, -110 EUR, +66 PLN |
| opcja | 430 | 128 / 302 | -5.178% | -8,47…-1,88% | -3.08 | <1% | 121 | -22864 USD, -2921 EUR, +3522 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 11 | 4 / 7 | +0.001% | -0,12…+0,12% | 0.01 | 50% | 0 | +0 EUR |
| ETF USA | 17 | 1 / 16 | -0.464% | -0,59…-0,34% | -7.41 | <1% | 0 | -79 USD |
| akcje USA | 21 | 4 / 17 | -0.381% | -0,68…-0,09% | -2.53 | <1% | 1 | -80 USD |
| krypto | 140 | 40 / 100 | -0.603% | -0,77…-0,44% | -7.25 | <1% | 14 | -845 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 57 | 9 / 48 | -5.401% | -8,01…-2,79% | -4.06 | <1% | 5 | -3079 EUR |
| ETF USA | 83 | 19 / 64 | -4.198% | -7,22…-1,17% | -2.72 | <1% | 19 | -3484 USD |
| GPW | 177 | 73 / 104 | +1.934% | -5,35…+9,21% | 0.52 | 70% | 61 | +3422 PLN |
| akcje USA | 99 | 23 / 76 | -5.052% | -7,93…-2,18% | -3.44 | <1% | 23 | -5002 USD |
| krypto | 666 | 195 / 471 | -2.718% | -3,38…-2,06% | -8.08 | <1% | 192 | -18104 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 208 | 89 / 119 | -0.068% | -0,22…+0,09% | -0.85 | 20% | 87 | +210 USD, -57 EUR, -294 PLN |
| CFD · wzrost | 222 | 66 / 156 | -0.457% | -0,59…-0,33% | -6.79 | <1% | 60 | -1151 USD, +9 EUR, +128 PLN |
| kupno · wzrost | 222 | 36 / 186 | -1.273% | -1,42…-1,13% | -16.98 | <1% | 32 | -2783 USD, -110 EUR, +66 PLN |
| opcja · spadek | 208 | 72 / 136 | -6.974% | -9,79…-4,16% | -4.86 | <1% | 71 | -1701 USD, -2809 EUR, -9996 PLN |
| opcja · wzrost | 222 | 56 / 166 | -3.495% | -9,31…+2,32% | -1.18 | 12% | 50 | -21163 USD, -112 EUR, +13517 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 1 / 3 | -2.221% | -5,43…+0,99% | -1.36 | 9% | 1 | -89 PLN |
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +5.390% | – | – | – | 2 | +108 USD |
| D3 RSI(2) skrajny · krypto | 3 | 3 / 0 | +1.892% | -0,36…+4,15% | 1.64 | 95% | 3 | +57 USD |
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
| H3 wybicie 20 świec · akcje USA | 19 | 4 / 15 | -2.694% | -8,04…+2,65% | -0.99 | 16% | 4 | -512 USD |
| H3 wybicie 20 świec · krypto | 138 | 37 / 101 | -2.278% | -3,36…-1,19% | -4.11 | <1% | 37 | -3143 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 49 | 13 / 36 | -3.847% | -7,49…-0,20% | -2.07 | 2% | 13 | -1885 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.972% | -9,30…+21,24% | 0.77 | 78% | 24 | +4419 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 57 | 12 / 45 | -5.476% | -9,41…-1,54% | -2.73 | <1% | 12 | -3121 USD |
| H4 kup i sprzedaj naraz · krypto | 308 | 88 / 220 | -2.817% | -3,87…-1,77% | -5.26 | <1% | 85 | -8677 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 9 | 0 / 9 | -9.136% | -17,64…-0,63% | -2.11 | 2% | 0 | -822 USD |
| H5 powrót do średniej · GPW | 22 | 3 / 19 | -13.270% | -22,25…-4,29% | -2.9 | <1% | 3 | -2919 PLN |
| H5 powrót do średniej · akcje USA | 11 | 1 / 10 | -8.835% | -16,88…-0,79% | -2.15 | 2% | 1 | -972 USD |
| H5 powrót do średniej · krypto | 97 | 39 / 58 | -2.153% | -3,65…-0,66% | -2.83 | <1% | 39 | -2088 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 68 | 25 / 43 | +8.714% | -9,38…+26,81% | 0.94 | 83% | 22 | -447 USD, +6372 PLN |
| panika | 201 | 48 / 153 | -4.036% | -5,29…-2,78% | -6.3 | <1% | 43 | -4128 USD, -3079 EUR, -906 PLN |
| trend spadkowy | 757 | 232 / 525 | -2.744% | -3,56…-1,93% | -6.57 | <1% | 221 | -20404 USD, -371 PLN |
| trend wzrostowy | 56 | 14 / 42 | -5.863% | -9,91…-1,81% | -2.84 | <1% | 14 | -1611 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 7 | 6 / 1 | +2.109% | -0,79…+5,01% | 1.43 | 92% | 6 | +165 USD, -17 PLN |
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
| H3 wybicie 20 świec · trend spadkowy | 157 | 57 / 100 | -0.718% | -2,15…+0,71% | -0.98 | 16% | 54 | -2997 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 9 | 2 / 7 | -2.218% | -11,60…+7,17% | -0.46 | 32% | 2 | -62 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 33 | 12 / 21 | +15.294% | -17,85…+48,44% | 0.9 | 82% | 9 | -242 USD, +5289 PLN |
| H4 kup i sprzedaj naraz · panika | 90 | 27 / 63 | -3.740% | -5,67…-1,81% | -3.79 | <1% | 26 | -2298 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 345 | 102 / 243 | -2.642% | -3,96…-1,33% | -3.94 | <1% | 94 | -9951 USD, +835 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 35 | 8 / 27 | -7.792% | -13,08…-2,50% | -2.89 | <1% | 8 | -1193 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 23 | 5 / 18 | -6.241% | -10,29…-2,19% | -3.02 | <1% | 5 | -493 USD, -732 EUR, -210 PLN |
| H5 powrót do średniej · trend spadkowy | 110 | 35 / 75 | -4.381% | -6,31…-2,45% | -4.44 | <1% | 35 | -3107 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 6 | 1 / 5 | -4.712% | -11,93…+2,51% | -1.28 | 10% | 1 | -283 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 104 | 0 / 104 | -5.441% | -6,71…-4,17% | -8.39 | <1% | 0 | -4378 USD, -643 EUR, -638 PLN |
| koszty | 127 | 0 / 127 | -2.128% | -2,60…-1,65% | -8.74 | <1% | 0 | -2121 USD, -348 EUR, -233 PLN |
| stop | 513 | 0 / 513 | -9.536% | -10,60…-8,48% | -17.64 | <1% | 0 | -33381 USD, -2369 EUR, -13168 PLN |
| sygnał | 19 | 0 / 19 | -5.880% | -8,86…-2,90% | -3.86 | <1% | 0 | -924 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 99 | 23 / 76 | -5.052% | -7,93…-2,18% | -3.44 | <1% | 23 | -5002 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 41 | +0.082 pkt % | 0.28 | nie |
| H1 przecięcie średnich | kupno | 17 | -0.367 pkt % | -1.05 | nie |
| H1 przecięcie średnich | opcja | 41 | +0.446 pkt % | 0.13 | nie |
| H2 RSI odbicie | CFD | 21 | +0.056 pkt % | 0.22 | nie |
| H2 RSI odbicie | kupno | 11 | -0.292 pkt % | -0.74 | nie |
| H2 RSI odbicie | opcja | 21 | +1.892 pkt % | 0.41 | nie |
| H3 wybicie 20 świec | CFD | 82 | +0.095 pkt % | 0.79 | nie |
| H3 wybicie 20 świec | kupno | 48 | -0.016 pkt % | -0.11 | nie |
| H3 wybicie 20 świec | opcja | 82 | +6.010 pkt % | 1.59 | nie |
| H4 kup i sprzedaj naraz | CFD | 167 | +0.142 pkt % | 1.24 | nie |
| H4 kup i sprzedaj naraz | kupno | 90 | +0.039 pkt % | 0.29 | nie |
| H4 kup i sprzedaj naraz | opcja | 167 | +3.333 pkt % | 1.29 | nie |
| H5 powrót do średniej | CFD | 50 | +0.080 pkt % | 0.41 | nie |
| H5 powrót do średniej | kupno | 25 | -0.317 pkt % | -1.26 | nie |
| H5 powrót do średniej | opcja | 50 | +0.872 pkt % | 0.42 | nie |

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
| AAPL | kupno | wzrost | 346.89 | 338.34 | -2.56% (-26 USD) |
| AAPL | CFD | wzrost | 346.89 | 338.34 | -2.62% (-26 USD) |
| AAPL | CFD | spadek | 346.89 | 338.34 | +2.31% (+23 USD) |
| MSFT | kupno | wzrost | 465.9225 | 460.3 | -1.31% (-13 USD) |
| MSFT | CFD | wzrost | 465.9225 | 460.3 | -1.36% (-14 USD) |
| MSFT | CFD | spadek | 465.9225 | 460.3 | +1.05% (+11 USD) |
| NVDA | kupno | wzrost | 137.878 | 136.675 | -0.97% (-10 USD) |
| NVDA | CFD | wzrost | 137.878 | 136.675 | -1.03% (-10 USD) |
| NVDA | CFD | spadek | 137.878 | 136.675 | +0.72% (+7 USD) |
| AMZN | kupno | wzrost | 272.18 | 271.0401 | -0.52% (-5 USD) |
| AMZN | CFD | wzrost | 272.18 | 271.0401 | -0.57% (-6 USD) |
| AMZN | CFD | spadek | 272.18 | 271.0401 | +0.27% (+3 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.45 | -1.25% (-12 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.45 | -1.30% (-13 USD) |
| TSLA | CFD | spadek | 388.907 | 384.45 | +0.99% (+10 USD) |
| META | kupno | wzrost | 726.67 | 703.22 | -3.33% (-33 USD) |
| META | CFD | wzrost | 726.67 | 703.22 | -3.38% (-34 USD) |
| META | CFD | spadek | 726.67 | 703.22 | +3.07% (+31 USD) |
| JPM | kupno | wzrost | 310.37 | 308.57 | -0.68% (-7 USD) |
| JPM | CFD | wzrost | 310.37 | 308.57 | -0.73% (-7 USD) |
| JPM | CFD | spadek | 310.37 | 308.57 | +0.43% (+4 USD) |
| XOM | kupno | wzrost | 161.3 | 162.035 | +0.36% (+4 USD) |
| XOM | CFD | wzrost | 161.3 | 162.035 | +0.30% (+3 USD) |
| XOM | CFD | spadek | 161.3 | 162.035 | -0.61% (-6 USD) |
| SPY | kupno | wzrost | 736.55 | 729.775 | -1.02% (-10 USD) |
| SPY | CFD | wzrost | 736.55 | 729.775 | -1.03% (-10 USD) |
| SPY | CFD | spadek | 736.55 | 729.775 | +0.81% (+8 USD) |
| QQQ | kupno | wzrost | 676.042 | 669.01 | -1.14% (-11 USD) |
| QQQ | CFD | wzrost | 676.042 | 669.01 | -1.15% (-12 USD) |
| QQQ | CFD | spadek | 676.042 | 669.01 | +0.93% (+9 USD) |
| IWM | kupno | wzrost | 267.23 | 262.415 | -1.90% (-19 USD) |
| IWM | CFD | wzrost | 267.23 | 262.415 | -1.91% (-19 USD) |
| IWM | CFD | spadek | 267.23 | 262.415 | +1.69% (+17 USD) |
| GLD | kupno | wzrost | 328.95 | 322.42 | -2.09% (-21 USD) |
| GLD | CFD | wzrost | 328.95 | 322.42 | -2.10% (-21 USD) |
| GLD | CFD | spadek | 328.95 | 322.42 | +1.87% (+19 USD) |
| TLT | kupno | wzrost | 79.748 | 79.25 | -0.72% (-7 USD) |
| TLT | CFD | wzrost | 79.748 | 79.25 | -0.74% (-7 USD) |
| TLT | CFD | spadek | 79.748 | 79.25 | +0.51% (+5 USD) |
| EEM | kupno | wzrost | 56.26 | 56.39 | +0.13% (+1 USD) |
| EEM | CFD | wzrost | 56.26 | 56.39 | +0.12% (+1 USD) |
| EEM | CFD | spadek | 56.26 | 56.39 | -0.34% (-3 USD) |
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
- Suma długich w USD: -564
- Suma długich w EUR: +17
- Suma długich w PLN: +71

To nie jest porada inwestycyjna.