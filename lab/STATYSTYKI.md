# Laboratorium na papierze: stan na 2026-12-30 13:59 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 941, na zysk: 287, na stratę: 654; pozycji, które były na minusie i zamknęły się na plusie: 272.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 10 | 4 / 6 | +0.056% | -3,26…+3,37% | 0.03 | 51% | 4 | +150 USD, -145 PLN |
| H1 przecięcie średnich | 93 | 22 / 71 | -3.341% | -5,60…-1,08% | -2.9 | <1% | 22 | -3190 USD, +83 PLN |
| H2 RSI odbicie | 61 | 13 / 48 | -7.874% | -11,96…-3,79% | -3.77 | <1% | 13 | -1465 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 214 | 73 / 141 | +0.333% | -2,27…+2,93% | 0.25 | 60% | 70 | -2947 USD, -235 EUR, +3894 PLN |
| H4 kup i sprzedaj naraz | 447 | 141 / 306 | -1.625% | -4,31…+1,06% | -1.19 | 12% | 129 | -10785 USD, -897 EUR, +4417 PLN |
| H5 powrót do średniej | 116 | 34 / 82 | -5.091% | -7,40…-2,78% | -4.32 | <1% | 34 | -2463 USD, -732 EUR, -2710 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 376 | 138 / 238 | -0.251% | -0,36…-0,14% | -4.37 | <1% | 132 | -726 USD, -55 EUR, -161 PLN |
| kupno | 189 | 36 / 153 | -1.180% | -1,35…-1,01% | -13.7 | <1% | 32 | -2205 USD, -96 EUR, +70 PLN |
| opcja | 376 | 113 / 263 | -4.571% | -8,27…-0,88% | -2.42 | <1% | 108 | -17769 USD, -3115 EUR, +3695 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.376% | -0,66…-0,09% | -2.59 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 128 | 41 / 87 | -0.535% | -0,71…-0,36% | -5.85 | <1% | 14 | -684 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 51 | 5 / 46 | -6.404% | -9,16…-3,65% | -4.55 | <1% | 5 | -3266 EUR |
| ETF USA | 41 | 11 / 30 | -4.002% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 172 | 72 / 100 | +2.095% | -5,40…+9,59% | 0.55 | 71% | 60 | +3604 PLN |
| akcje USA | 67 | 14 / 53 | -5.831% | -9,23…-2,43% | -3.36 | <1% | 14 | -3906 USD |
| krypto | 610 | 185 / 425 | -2.484% | -3,17…-1,80% | -7.08 | <1% | 182 | -15153 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 187 | 73 / 114 | -0.113% | -0,28…+0,05% | -1.35 | 9% | 71 | +137 USD, -57 EUR, -291 PLN |
| CFD · wzrost | 189 | 65 / 124 | -0.387% | -0,54…-0,23% | -4.98 | <1% | 61 | -863 USD, +2 EUR, +130 PLN |
| kupno · wzrost | 189 | 36 / 153 | -1.180% | -1,35…-1,01% | -13.7 | <1% | 32 | -2205 USD, -96 EUR, +70 PLN |
| opcja · spadek | 187 | 59 / 128 | -8.411% | -11,32…-5,51% | -5.68 | <1% | 58 | -3075 USD, -2809 EUR, -9845 PLN |
| opcja · wzrost | 189 | 54 / 135 | -0.772% | -7,50…+5,96% | -0.22 | 41% | 50 | -14694 USD, -305 EUR, +13540 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 0 / 4 | -3.617% | -7,45…+0,21% | -1.85 | 3% | 0 | -145 PLN |
| D3 RSI(2) skrajny · krypto | 6 | 4 / 2 | +2.504% | -1,44…+6,45% | 1.24 | 89% | 4 | +150 USD |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 81 | 19 / 62 | -2.936% | -5,20…-0,68% | -2.55 | <1% | 19 | -2378 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 6 | 1 / 5 | -8.641% | -19,83…+2,55% | -1.51 | 7% | 1 | -518 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.506% | -6,70…-0,31% | -2.15 | 2% | 9 | -947 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 53 | 30 / 23 | +7.348% | -2,53…+17,22% | 1.46 | 93% | 27 | +3894 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.763% | -8,04…+0,51% | -1.72 | 4% | 2 | -527 USD |
| H3 wybicie 20 świec · krypto | 123 | 37 / 86 | -1.992% | -3,15…-0,83% | -3.37 | <1% | 37 | -2450 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.044% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.970% | -9,30…+21,24% | 0.77 | 78% | 24 | +4417 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.288% | -10,13…-0,45% | -2.14 | 2% | 10 | -2115 USD |
| H4 kup i sprzedaj naraz · krypto | 288 | 86 / 202 | -2.589% | -3,66…-1,51% | -4.72 | <1% | 83 | -7457 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 20 | 3 / 17 | -13.548% | -23,34…-3,75% | -2.71 | <1% | 3 | -2710 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 85 | 30 / 55 | -2.437% | -4,04…-0,83% | -2.98 | <1% | 30 | -2071 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 61 | 23 / 38 | +9.952% | -10,19…+30,09% | 0.97 | 83% | 20 | -276 USD, +6347 PLN |
| panika | 175 | 41 / 134 | -4.281% | -5,64…-2,92% | -6.17 | <1% | 40 | -3582 USD, -3266 EUR, -644 PLN |
| trend spadkowy | 664 | 215 / 449 | -2.328% | -3,19…-1,47% | -5.29 | <1% | 204 | -15031 USD, -427 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.497% | -12,80…-4,20% | -3.87 | <1% | 8 | -1811 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 8 | 4 / 4 | +0.969% | -2,75…+4,68% | 0.51 | 69% | 4 | +150 USD, -73 PLN |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.171% | -7,88…+1,54% | -1.32 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 74 | 17 / 57 | -2.992% | -5,50…-0,48% | -2.34 | <1% | 17 | -2297 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.883% | -16,67…-5,10% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 40 | 10 / 30 | -6.575% | -10,16…-2,99% | -3.59 | <1% | 10 | -1201 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 21 | 9 / 12 | +12.552% | -11,34…+36,44% | 1.03 | 85% | 9 | +2636 PLN |
| H3 wybicie 20 świec · panika | 44 | 7 / 37 | -2.441% | -4,23…-0,66% | -2.68 | <1% | 7 | -366 USD, -235 EUR, -473 PLN |
| H3 wybicie 20 świec · trend spadkowy | 142 | 57 / 85 | -0.236% | -1,75…+1,27% | -0.31 | 38% | 54 | -2205 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 28 | 10 / 18 | +17.898% | -21,15…+56,94% | 0.9 | 82% | 7 | -276 USD, +5287 PLN |
| H4 kup i sprzedaj naraz · panika | 83 | 25 / 58 | -3.888% | -5,89…-1,89% | -3.81 | <1% | 24 | -2159 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 309 | 100 / 209 | -2.100% | -3,50…-0,70% | -2.95 | <1% | 92 | -7324 USD, +835 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 91 | 27 / 64 | -4.249% | -6,29…-2,21% | -4.09 | <1% | 27 | -2154 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 93 | 0 / 93 | -5.562% | -6,92…-4,20% | -8.02 | <1% | 0 | -4101 USD, -643 EUR, -428 PLN |
| koszty | 125 | 0 / 125 | -2.191% | -2,70…-1,68% | -8.46 | <1% | 0 | -2170 USD, -334 EUR, -235 PLN |
| stop | 417 | 0 / 417 | -9.772% | -10,99…-8,56% | -15.75 | <1% | 0 | -25188 USD, -2369 EUR, -13193 PLN |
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
| H1 przecięcie średnich | CFD | 35 | +0.223 pkt % | 0.65 | nie |
| H1 przecięcie średnich | kupno | 15 | -0.252 pkt % | -0.65 | nie |
| H1 przecięcie średnich | opcja | 35 | +2.409 pkt % | 0.64 | nie |
| H2 RSI odbicie | CFD | 19 | +0.036 pkt % | 0.13 | nie |
| H2 RSI odbicie | kupno | 9 | -0.354 pkt % | -0.73 | nie |
| H2 RSI odbicie | opcja | 19 | +2.633 pkt % | 0.56 | nie |
| H3 wybicie 20 świec | CFD | 71 | +0.059 pkt % | 0.42 | nie |
| H3 wybicie 20 świec | kupno | 34 | -0.224 pkt % | -1.2 | nie |
| H3 wybicie 20 świec | opcja | 71 | +2.832 pkt % | 0.64 | nie |
| H4 kup i sprzedaj naraz | CFD | 130 | +0.223 pkt % | 1.73 | nie |
| H4 kup i sprzedaj naraz | kupno | 67 | +0.077 pkt % | 0.46 | nie |
| H4 kup i sprzedaj naraz | opcja | 130 | +4.684 pkt % | 1.5 | nie |
| H5 powrót do średniej | CFD | 39 | +0.166 pkt % | 0.73 | nie |
| H5 powrót do średniej | kupno | 19 | -0.105 pkt % | -0.36 | nie |
| H5 powrót do średniej | opcja | 39 | +2.205 pkt % | 0.83 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48630.6484 | -2.67% (-27 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48630.6484 | -2.88% (-29 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48630.6484 | +2.05% (+21 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1576.48 | -0.90% (-9 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1576.48 | -1.12% (-11 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1576.48 | +0.29% (+3 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.27 | -1.88% (-19 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.27 | -2.09% (-21 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.27 | +1.27% (+13 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7548 | -7.95% (-79 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7548 | -8.16% (-82 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7548 | +7.34% (+73 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 460.49 | -1.69% (-17 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 460.49 | -1.90% (-19 USD) |
| BNB-USD | CFD | spadek | 467.44 | 460.49 | +1.07% (+11 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0468 | -7.15% (-71 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0468 | -7.36% (-74 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0468 | +6.53% (+65 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 173.16 | +1.03% (+10 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 173.16 | +1.07% (+11 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 173.16 | -1.38% (-14 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.365 | +0.80% (+8 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.365 | +0.85% (+8 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.365 | -1.15% (-12 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 755.74 | +0.76% (+8 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 755.74 | +0.81% (+8 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 755.74 | -1.11% (-11 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.72 | +3.14% (+31 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.72 | +3.29% (+33 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.72 | -3.80% (-38 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.94 | +5.73% (+57 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.94 | +5.88% (+59 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.94 | -6.39% (-64 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.24 | +2.03% (+20 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.24 | +2.17% (+22 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.24 | -2.68% (-27 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.25 | +1.82% (+18 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.25 | +1.97% (+20 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.25 | -2.48% (-25 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 305.8 | -1.56% (-16 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 305.8 | -1.42% (-14 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 305.8 | +0.91% (+9 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.85 | -1.13% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.85 | -0.98% (-10 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.85 | +0.48% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32820.0 | +0.77% (+8 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32820.0 | +0.92% (+9 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32820.0 | -1.43% (-14 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.57 | +0.22% (+2 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.57 | +0.36% (+4 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.57 | -0.87% (-9 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.89 | +2.24% (+22 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.89 | +2.39% (+24 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.89 | -2.89% (-29 PLN) |
- Suma długich w USD: -335
- Suma długich w EUR: +17
- Suma długich w PLN: +87

To nie jest porada inwestycyjna.