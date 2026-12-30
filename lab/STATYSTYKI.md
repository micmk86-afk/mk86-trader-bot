# Laboratorium na papierze: stan na 2026-12-30 11:58 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 912, na zysk: 280, na stratę: 632; pozycji, które były na minusie i zamknęły się na plusie: 265.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 10 | 4 / 6 | +0.395% | -2,56…+3,35% | 0.26 | 60% | 4 | +155 USD, -115 PLN |
| H1 przecięcie średnich | 93 | 22 / 71 | -3.341% | -5,60…-1,08% | -2.9 | <1% | 22 | -3190 USD, +83 PLN |
| H2 RSI odbicie | 57 | 10 / 47 | -9.052% | -13,11…-5,00% | -4.38 | <1% | 10 | -1465 USD, -1401 EUR, -2293 PLN |
| H3 wybicie 20 świec | 199 | 72 / 127 | +0.707% | -2,06…+3,48% | 0.5 | 69% | 69 | -2814 USD, -235 EUR, +4456 PLN |
| H4 kup i sprzedaj naraz | 439 | 139 / 300 | -1.585% | -4,32…+1,15% | -1.14 | 13% | 127 | -10775 USD, -897 EUR, +4716 PLN |
| H5 powrót do średniej | 114 | 33 / 81 | -5.157% | -7,51…-2,81% | -4.3 | <1% | 33 | -2463 USD, -732 EUR, -2683 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 365 | 132 / 233 | -0.255% | -0,37…-0,14% | -4.35 | <1% | 126 | -725 USD, -55 EUR, -152 PLN |
| kupno | 182 | 36 / 146 | -1.185% | -1,36…-1,01% | -13.26 | <1% | 32 | -2168 USD, -96 EUR, +107 PLN |
| opcja | 365 | 112 / 253 | -4.539% | -8,33…-0,74% | -2.34 | <1% | 107 | -17660 USD, -3115 EUR, +4207 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.376% | -0,66…-0,09% | -2.59 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 124 | 38 / 86 | -0.554% | -0,74…-0,37% | -5.92 | <1% | 14 | -687 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 51 | 5 / 46 | -6.404% | -9,16…-3,65% | -4.55 | <1% | 5 | -3266 EUR |
| ETF USA | 41 | 11 / 30 | -4.002% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 155 | 67 / 88 | +2.685% | -5,59…+10,96% | 0.64 | 74% | 55 | +4162 PLN |
| akcje USA | 67 | 14 / 53 | -5.831% | -9,23…-2,43% | -3.36 | <1% | 14 | -3906 USD |
| krypto | 598 | 183 / 415 | -2.509% | -3,21…-1,81% | -7.02 | <1% | 180 | -15005 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 183 | 69 / 114 | -0.127% | -0,29…+0,04% | -1.5 | 7% | 67 | +137 USD, -57 EUR, -312 PLN |
| CFD · wzrost | 182 | 63 / 119 | -0.384% | -0,54…-0,23% | -4.79 | <1% | 59 | -862 USD, +2 EUR, +161 PLN |
| kupno · wzrost | 182 | 36 / 146 | -1.185% | -1,36…-1,01% | -13.26 | <1% | 32 | -2168 USD, -96 EUR, +107 PLN |
| opcja · spadek | 183 | 58 / 125 | -8.733% | -11,66…-5,81% | -5.85 | <1% | 57 | -3075 USD, -2809 EUR, -10097 PLN |
| opcja · wzrost | 182 | 54 / 128 | -0.322% | -7,30…+6,65% | -0.09 | 46% | 50 | -14585 USD, -305 EUR, +14304 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 0 / 4 | -2.878% | -6,17…+0,41% | -1.72 | 4% | 0 | -115 PLN |
| D3 RSI(2) skrajny · krypto | 6 | 4 / 2 | +2.577% | -1,00…+6,15% | 1.41 | 92% | 4 | +155 USD |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 81 | 19 / 62 | -2.936% | -5,20…-0,68% | -2.55 | <1% | 19 | -2378 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 6 | 1 / 5 | -8.641% | -19,83…+2,55% | -1.51 | 7% | 1 | -518 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.506% | -6,70…-0,31% | -2.15 | 2% | 9 | -947 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 47 | 30 / 17 | +9.480% | -1,45…+20,41% | 1.7 | 96% | 27 | +4456 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.763% | -8,04…+0,51% | -1.72 | 4% | 2 | -527 USD |
| H3 wybicie 20 świec · krypto | 114 | 36 / 78 | -2.033% | -3,28…-0,78% | -3.19 | <1% | 36 | -2317 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.044% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 69 | 32 / 37 | +6.834% | -9,52…+23,19% | 0.82 | 79% | 23 | +4716 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.288% | -10,13…-0,45% | -2.14 | 2% | 10 | -2115 USD |
| H4 kup i sprzedaj naraz · krypto | 285 | 85 / 200 | -2.613% | -3,70…-1,53% | -4.72 | <1% | 82 | -7447 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 18 | 2 / 16 | -14.906% | -25,63…-4,18% | -2.72 | <1% | 2 | -2683 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 85 | 30 / 55 | -2.437% | -4,04…-0,83% | -2.98 | <1% | 30 | -2071 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 50 | 21 / 29 | +13.041% | -11,39…+37,47% | 1.05 | 85% | 18 | -276 USD, +6796 PLN |
| panika | 172 | 41 / 131 | -4.313% | -5,70…-2,93% | -6.11 | <1% | 40 | -3508 USD, -3266 EUR, -644 PLN |
| trend spadkowy | 649 | 210 / 439 | -2.354% | -3,23…-1,47% | -5.23 | <1% | 199 | -14957 USD, -318 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.497% | -12,80…-4,20% | -3.87 | <1% | 8 | -1811 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 8 | 4 / 4 | +1.393% | -1,74…+4,52% | 0.87 | 81% | 4 | +155 USD, -43 PLN |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.171% | -7,88…+1,54% | -1.32 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 74 | 17 / 57 | -2.992% | -5,50…-0,48% | -2.34 | <1% | 17 | -2297 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.883% | -16,67…-5,10% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 38 | 9 / 29 | -6.851% | -10,61…-3,09% | -3.57 | <1% | 9 | -1201 USD, -1403 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 15 | 9 / 6 | +21.314% | -11,13…+53,76% | 1.29 | 90% | 9 | +3197 PLN |
| H3 wybicie 20 świec · panika | 41 | 7 / 34 | -2.440% | -4,35…-0,53% | -2.51 | <1% | 7 | -292 USD, -235 EUR, -473 PLN |
| H3 wybicie 20 świec · trend spadkowy | 136 | 56 / 80 | -0.203% | -1,78…+1,37% | -0.25 | 40% | 53 | -2146 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 25 | 10 / 15 | +21.132% | -22,49…+64,75% | 0.95 | 83% | 7 | -276 USD, +5559 PLN |
| H4 kup i sprzedaj naraz · panika | 83 | 25 / 58 | -3.888% | -5,89…-1,89% | -3.81 | <1% | 24 | -2159 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 304 | 98 / 206 | -2.123% | -3,54…-0,70% | -2.93 | <1% | 90 | -7314 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 89 | 26 / 63 | -4.315% | -6,39…-2,23% | -4.07 | <1% | 26 | -2154 USD, -1686 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 90 | 0 / 90 | -5.665% | -7,06…-4,27% | -7.95 | <1% | 0 | -4027 USD, -643 EUR, -428 PLN |
| koszty | 115 | 0 / 115 | -2.204% | -2,75…-1,66% | -7.94 | <1% | 0 | -2086 USD, -334 EUR, -115 PLN |
| stop | 408 | 0 / 408 | -9.784% | -11,02…-8,55% | -15.57 | <1% | 0 | -25189 USD, -2369 EUR, -12360 PLN |
| sygnał | 19 | 0 / 19 | -5.880% | -8,86…-2,90% | -3.86 | <1% | 0 | -924 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 67 | 14 / 53 | -5.831% | -9,23…-2,43% | -3.36 | <1% | 14 | -3906 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 34 | +0.215 pkt % | 0.61 | nie |
| H1 przecięcie średnich | kupno | 15 | -0.252 pkt % | -0.65 | nie |
| H1 przecięcie średnich | opcja | 34 | +2.342 pkt % | 0.61 | nie |
| H2 RSI odbicie | CFD | 17 | -0.193 pkt % | -0.76 | nie |
| H2 RSI odbicie | kupno | 9 | -0.354 pkt % | -0.73 | nie |
| H2 RSI odbicie | opcja | 17 | -2.417 pkt % | -0.83 | nie |
| H3 wybicie 20 świec | CFD | 66 | +0.097 pkt % | 0.71 | nie |
| H3 wybicie 20 świec | kupno | 29 | -0.186 pkt % | -1.11 | nie |
| H3 wybicie 20 świec | opcja | 66 | +3.850 pkt % | 0.87 | nie |
| H4 kup i sprzedaj naraz | CFD | 132 | +0.198 pkt % | 1.6 | nie |
| H4 kup i sprzedaj naraz | kupno | 68 | +0.022 pkt % | 0.13 | nie |
| H4 kup i sprzedaj naraz | opcja | 132 | +2.207 pkt % | 1.31 | nie |
| H5 powrót do średniej | CFD | 40 | +0.126 pkt % | 0.55 | nie |
| H5 powrót do średniej | kupno | 19 | -0.187 pkt % | -0.6 | nie |
| H5 powrót do średniej | opcja | 40 | +1.973 pkt % | 0.74 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48789.5195 | -2.35% (-23 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48789.5195 | -2.56% (-26 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48789.5195 | +1.74% (+17 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1578.62 | -0.77% (-8 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1578.62 | -0.98% (-10 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1578.62 | +0.16% (+2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.4 | -1.67% (-17 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.4 | -1.88% (-19 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.4 | +1.06% (+11 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7571 | -7.67% (-77 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7571 | -7.88% (-79 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7571 | +7.06% (+71 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 461.44 | -1.48% (-15 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 461.44 | -1.69% (-17 USD) |
| BNB-USD | CFD | spadek | 467.44 | 461.44 | +0.87% (+9 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0468 | -6.99% (-70 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0468 | -7.20% (-72 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0468 | +6.38% (+64 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.4 | -1.11% (-11 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.4 | -1.14% (-11 USD) |
| AAPL | CFD | spadek | 346.89 | 343.4 | +0.87% (+9 USD) |
| MSFT | kupno | wzrost | 465.9225 | 461.84 | -0.98% (-10 USD) |
| MSFT | CFD | wzrost | 465.9225 | 461.84 | -1.01% (-10 USD) |
| MSFT | CFD | spadek | 465.9225 | 461.84 | +0.74% (+7 USD) |
| NVDA | kupno | wzrost | 137.878 | 140.11 | +1.52% (+15 USD) |
| NVDA | CFD | wzrost | 137.878 | 140.11 | +1.49% (+15 USD) |
| NVDA | CFD | spadek | 137.878 | 140.11 | -1.75% (-18 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.99 | +0.57% (+6 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.99 | +0.53% (+5 USD) |
| AMZN | CFD | spadek | 272.18 | 273.99 | -0.80% (-8 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.24 | -1.30% (-13 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.24 | -1.33% (-13 USD) |
| TSLA | CFD | spadek | 388.907 | 384.24 | +1.07% (+11 USD) |
| META | kupno | wzrost | 726.67 | 722.07 | -0.73% (-7 USD) |
| META | CFD | wzrost | 726.67 | 722.07 | -0.76% (-8 USD) |
| META | CFD | spadek | 726.67 | 722.07 | +0.50% (+5 USD) |
| JPM | kupno | wzrost | 310.37 | 311.19 | +0.16% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.19 | +0.13% (+1 USD) |
| JPM | CFD | spadek | 310.37 | 311.19 | -0.40% (-4 USD) |
| XOM | kupno | wzrost | 161.3 | 162.84 | +0.85% (+9 USD) |
| XOM | CFD | wzrost | 161.3 | 162.84 | +0.82% (+8 USD) |
| XOM | CFD | spadek | 161.3 | 162.84 | -1.09% (-11 USD) |
| SPY | kupno | wzrost | 736.55 | 736.27 | -0.14% (-1 USD) |
| SPY | CFD | wzrost | 736.55 | 736.27 | -0.13% (-1 USD) |
| SPY | CFD | spadek | 736.55 | 736.27 | -0.05% (-1 USD) |
| QQQ | kupno | wzrost | 676.042 | 674.72 | -0.30% (-3 USD) |
| QQQ | CFD | wzrost | 676.042 | 674.72 | -0.29% (-3 USD) |
| QQQ | CFD | spadek | 676.042 | 674.72 | +0.10% (+1 USD) |
| IWM | kupno | wzrost | 267.23 | 266.58 | -0.34% (-3 USD) |
| IWM | CFD | wzrost | 267.23 | 266.58 | -0.34% (-3 USD) |
| IWM | CFD | spadek | 267.23 | 266.58 | +0.15% (+2 USD) |
| GLD | kupno | wzrost | 328.95 | 324.24 | -1.53% (-15 USD) |
| GLD | CFD | wzrost | 328.95 | 324.24 | -1.52% (-15 USD) |
| GLD | CFD | spadek | 328.95 | 324.24 | +1.34% (+13 USD) |
| TLT | kupno | wzrost | 79.748 | 79.45 | -0.47% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.45 | -0.47% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.45 | +0.28% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.73 | +0.74% (+7 USD) |
| EEM | CFD | wzrost | 56.26 | 56.73 | +0.74% (+7 USD) |
| EEM | CFD | spadek | 56.26 | 56.73 | -0.93% (-9 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 172.8 | +0.82% (+8 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.8 | +0.87% (+9 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.8 | -1.17% (-12 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.125 | +0.62% (+6 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.125 | +0.67% (+7 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.125 | -0.97% (-10 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 754.22 | +0.56% (+6 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 754.22 | +0.60% (+6 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 754.22 | -0.91% (-9 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.4 | +2.84% (+28 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.4 | +2.99% (+30 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.4 | -3.49% (-35 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.9 | +5.70% (+57 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.9 | +5.85% (+58 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.9 | -6.35% (-64 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.18 | +1.94% (+19 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.18 | +2.09% (+21 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.18 | -2.59% (-26 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.0 | +1.72% (+17 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.0 | +1.87% (+19 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.0 | -2.37% (-24 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 305.4 | -1.69% (-17 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 305.4 | -1.54% (-15 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 305.4 | +1.04% (+10 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 75.27 | -0.57% (-6 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 75.27 | -0.42% (-4 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 75.27 | -0.08% (-1 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32900.0 | +1.02% (+10 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32900.0 | +1.17% (+12 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32900.0 | -1.67% (-17 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.74 | +0.67% (+7 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.74 | +0.82% (+8 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.74 | -1.32% (-13 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.94 | +2.30% (+23 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.94 | +2.45% (+24 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.94 | -2.95% (-30 PLN) |
- Suma długich w USD: -321
- Suma długich w EUR: +11
- Suma długich w PLN: +94

To nie jest porada inwestycyjna.