# Laboratorium na papierze: stan na 2026-12-29 20:07 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 767, na zysk: 237, na stratę: 530; pozycji, które były na minusie i zamknęły się na plusie: 222.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 85 | 22 / 63 | -2.826% | -5,20…-0,45% | -2.33 | <1% | 22 | -2485 USD, +83 PLN |
| H2 RSI odbicie | 44 | 6 / 38 | -10.109% | -15,08…-5,14% | -3.99 | <1% | 6 | -1422 USD, -732 EUR, -2293 PLN |
| H3 wybicie 20 świec | 167 | 70 / 97 | +1.043% | -1,43…+3,52% | 0.83 | 80% | 67 | -2081 USD, -235 EUR, +4058 PLN |
| H4 kup i sprzedaj naraz | 369 | 114 / 255 | -2.449% | -4,80…-0,10% | -2.04 | 2% | 102 | -9176 USD, -897 EUR, +1036 PLN |
| H5 powrót do średniej | 100 | 25 / 75 | -6.111% | -8,70…-3,52% | -4.63 | <1% | 25 | -2530 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 304 | 109 / 195 | -0.270% | -0,40…-0,14% | -4.06 | <1% | 103 | -644 USD, -42 EUR, -136 PLN |
| kupno | 159 | 30 / 129 | -1.267% | -1,46…-1,08% | -13.16 | <1% | 26 | -2058 USD, -96 EUR, +140 PLN |
| opcja | 304 | 98 / 206 | -5.748% | -9,17…-2,33% | -3.3 | <1% | 93 | -14992 USD, -2460 EUR, -22 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 6 | 0 / 6 | -0.584% | -0,73…-0,44% | -7.76 | <1% | 0 | -35 USD |
| akcje USA | 8 | 2 / 6 | -0.394% | -1,08…+0,29% | -1.13 | 13% | 1 | -32 USD |
| krypto | 113 | 32 / 81 | -0.639% | -0,82…-0,46% | -6.94 | <1% | 10 | -722 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.771% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 24 | 0 / 24 | -9.206% | -14,04…-4,37% | -3.73 | <1% | 0 | -2209 USD |
| GPW | 133 | 59 / 74 | -0.014% | -6,98…+6,96% | -0.0 | 50% | 47 | -19 PLN |
| akcje USA | 38 | 5 / 33 | -8.558% | -14,17…-2,95% | -2.99 | <1% | 5 | -3252 USD |
| krypto | 527 | 168 / 359 | -2.321% | -3,07…-1,57% | -6.04 | <1% | 165 | -12233 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 145 | 57 / 88 | -0.068% | -0,27…+0,13% | -0.67 | 25% | 55 | +263 USD, -43 EUR, -319 PLN |
| CFD · wzrost | 159 | 52 / 107 | -0.455% | -0,62…-0,29% | -5.34 | <1% | 48 | -908 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 159 | 30 / 129 | -1.267% | -1,46…-1,08% | -13.16 | <1% | 26 | -2058 USD, -96 EUR, +140 PLN |
| opcja · spadek | 145 | 51 / 94 | -8.883% | -12,28…-5,48% | -5.12 | <1% | 50 | -1013 USD, -2154 EUR, -9713 PLN |
| opcja · wzrost | 159 | 47 / 112 | -2.889% | -8,62…+2,84% | -0.99 | 16% | 43 | -13979 USD, -305 EUR, +9691 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 73 | 19 / 54 | -2.291% | -4,67…+0,08% | -1.89 | 3% | 19 | -1673 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 2 | 0 / 2 | -18.315% | – | – | – | 0 | -366 USD |
| H2 RSI odbicie · krypto | 24 | 6 / 18 | -4.399% | -7,77…-1,03% | -2.56 | <1% | 6 | -1056 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +10.679% | +1,06…+20,30% | 2.18 | 99% | 27 | +4058 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 98 | 36 / 62 | -1.622% | -3,00…-0,24% | -2.3 | 1% | 36 | -1590 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 17 | 0 / 17 | -9.838% | -15,98…-3,69% | -3.14 | <1% | 0 | -1672 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.727% | -11,38…+14,83% | 0.26 | 60% | 17 | +1036 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 21 | 3 / 18 | -8.333% | -16,98…+0,31% | -1.89 | 3% | 3 | -1750 USD |
| H4 kup i sprzedaj naraz · krypto | 256 | 82 / 174 | -2.248% | -3,39…-1,10% | -3.85 | <1% | 79 | -5754 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 2 | 0 / 2 | -18.477% | – | – | – | 0 | -370 USD |
| H5 powrót do średniej · krypto | 76 | 25 / 51 | -2.843% | -4,56…-1,13% | -3.25 | <1% | 25 | -2161 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 31 | 12 / 19 | +6.630% | -20,91…+34,17% | 0.47 | 68% | 9 | -209 USD, +2264 PLN |
| panika | 152 | 40 / 112 | -3.892% | -5,35…-2,43% | -5.22 | <1% | 39 | -2983 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 558 | 183 / 375 | -2.391% | -3,37…-1,41% | -4.77 | <1% | 172 | -13068 USD, -275 PLN |
| trend wzrostowy | 26 | 2 / 24 | -11.950% | -17,93…-5,97% | -3.91 | <1% | 2 | -1435 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 68 | 17 / 51 | -2.369% | -4,97…+0,23% | -1.79 | 4% | 17 | -1694 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.708% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 33 | 6 / 27 | -7.859% | -11,98…-3,74% | -3.74 | <1% | 6 | -1191 USD, -1403 PLN |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +27.691% | -8,80…+64,19% | 1.49 | 93% | 9 | +2492 PLN |
| H3 wybicie 20 świec · panika | 36 | 7 / 29 | -1.738% | -3,36…-0,12% | -2.1 | 2% | 7 | -225 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 115 | 54 / 61 | +0.338% | -1,44…+2,11% | 0.37 | 64% | 51 | -1481 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 14 | 3 / 11 | +11.933% | -41,42…+65,29% | 0.44 | 67% | 0 | -209 USD, +1879 PLN |
| H4 kup i sprzedaj naraz · panika | 76 | 24 / 52 | -3.777% | -5,92…-1,63% | -3.45 | <1% | 23 | -1803 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 262 | 85 / 177 | -2.137% | -3,71…-0,56% | -2.66 | <1% | 77 | -6459 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 17 | 2 / 15 | -13.172% | -21,47…-4,87% | -3.11 | <1% | 2 | -705 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 80 | 21 / 59 | -4.912% | -7,15…-2,67% | -4.3 | <1% | 21 | -2244 USD, -1686 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 58 | 0 / 58 | -5.544% | -7,12…-3,97% | -6.89 | <1% | 0 | -2144 USD, -643 EUR, -428 PLN |
| koszty | 83 | 0 / 83 | -1.834% | -2,35…-1,31% | -6.93 | <1% | 0 | -1134 USD, -334 EUR, -55 PLN |
| stop | 372 | 0 / 372 | -9.642% | -10,90…-8,38% | -15.03 | <1% | 0 | -23628 USD, -1700 EUR, -10542 PLN |
| sygnał | 17 | 0 / 17 | -5.699% | -8,84…-2,56% | -3.56 | <1% | 0 | -776 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 38 | 5 / 33 | -8.558% | -14,17…-2,95% | -2.99 | <1% | 5 | -3252 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 28 | +0.111 pkt % | 0.33 | nie |
| H1 przecięcie średnich | kupno | 14 | +0.188 pkt % | 0.7 | nie |
| H1 przecięcie średnich | opcja | 28 | +1.724 pkt % | 0.45 | nie |
| H2 RSI odbicie | CFD | 13 | -0.237 pkt % | -1.9 | nie |
| H2 RSI odbicie | kupno | 7 | -0.430 pkt % | -2.12 | nie |
| H2 RSI odbicie | opcja | 13 | -2.508 pkt % | -1.57 | nie |
| H3 wybicie 20 świec | CFD | 53 | +0.166 pkt % | 1.05 | nie |
| H3 wybicie 20 świec | kupno | 26 | -0.163 pkt % | -1.04 | nie |
| H3 wybicie 20 świec | opcja | 53 | +1.884 pkt % | 0.82 | nie |
| H4 kup i sprzedaj naraz | CFD | 115 | +0.264 pkt % | 2.09 | tak |
| H4 kup i sprzedaj naraz | kupno | 62 | +0.204 pkt % | 1.29 | nie |
| H4 kup i sprzedaj naraz | opcja | 115 | +3.893 pkt % | 2.58 | tak |
| H5 powrót do średniej | CFD | 35 | +0.127 pkt % | 0.51 | nie |
| H5 powrót do średniej | kupno | 16 | -0.287 pkt % | -0.77 | nie |
| H5 powrót do średniej | opcja | 35 | +1.767 pkt % | 0.67 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 47793.0 | -4.35% (-43 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 47793.0 | -4.54% (-45 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 47793.0 | +3.75% (+38 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1529.49 | -3.86% (-39 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1529.49 | -4.06% (-41 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1529.49 | +3.27% (+33 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.89 | -4.13% (-41 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.89 | -4.33% (-43 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.89 | +3.54% (+35 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7467 | -8.94% (-89 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7467 | -9.13% (-91 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7467 | +8.34% (+83 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 455.83 | -2.68% (-27 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 455.83 | -2.88% (-29 USD) |
| BNB-USD | CFD | spadek | 467.44 | 455.83 | +2.09% (+21 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0459 | -8.92% (-89 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0459 | -9.11% (-91 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0459 | +8.32% (+83 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.19 | -1.17% (-12 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.19 | -1.20% (-12 USD) |
| AAPL | CFD | spadek | 346.89 | 343.19 | +0.94% (+9 USD) |
| MSFT | kupno | wzrost | 465.9225 | 460.5994 | -1.24% (-12 USD) |
| MSFT | CFD | wzrost | 465.9225 | 460.5994 | -1.27% (-13 USD) |
| MSFT | CFD | spadek | 465.9225 | 460.5994 | +1.01% (+10 USD) |
| NVDA | kupno | wzrost | 137.878 | 139.53 | +1.10% (+11 USD) |
| NVDA | CFD | wzrost | 137.878 | 139.53 | +1.07% (+11 USD) |
| NVDA | CFD | spadek | 137.878 | 139.53 | -1.33% (-13 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.38 | +0.34% (+3 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.38 | +0.31% (+3 USD) |
| AMZN | CFD | spadek | 272.18 | 273.38 | -0.57% (-6 USD) |
| TSLA | kupno | wzrost | 388.907 | 383.33 | -1.53% (-15 USD) |
| TSLA | CFD | wzrost | 388.907 | 383.33 | -1.56% (-16 USD) |
| TSLA | CFD | spadek | 388.907 | 383.33 | +1.30% (+13 USD) |
| META | kupno | wzrost | 726.67 | 721.86 | -0.76% (-8 USD) |
| META | CFD | wzrost | 726.67 | 721.86 | -0.79% (-8 USD) |
| META | CFD | spadek | 726.67 | 721.86 | +0.53% (+5 USD) |
| JPM | kupno | wzrost | 310.37 | 310.93 | +0.08% (+1 USD) |
| JPM | CFD | wzrost | 310.37 | 310.93 | +0.05% (+1 USD) |
| JPM | CFD | spadek | 310.37 | 310.93 | -0.31% (-3 USD) |
| XOM | kupno | wzrost | 161.3 | 163.0001 | +0.95% (+10 USD) |
| XOM | CFD | wzrost | 161.3 | 163.0001 | +0.92% (+9 USD) |
| XOM | CFD | spadek | 161.3 | 163.0001 | -1.18% (-12 USD) |
| SPY | kupno | wzrost | 736.55 | 734.925 | -0.32% (-3 USD) |
| SPY | CFD | wzrost | 736.55 | 734.925 | -0.31% (-3 USD) |
| SPY | CFD | spadek | 736.55 | 734.925 | +0.13% (+1 USD) |
| QQQ | kupno | wzrost | 676.042 | 673.41 | -0.49% (-5 USD) |
| QQQ | CFD | wzrost | 676.042 | 673.41 | -0.48% (-5 USD) |
| QQQ | CFD | spadek | 676.042 | 673.41 | +0.30% (+3 USD) |
| IWM | kupno | wzrost | 267.23 | 265.86 | -0.61% (-6 USD) |
| IWM | CFD | wzrost | 267.23 | 265.86 | -0.60% (-6 USD) |
| IWM | CFD | spadek | 267.23 | 265.86 | +0.42% (+4 USD) |
| GLD | kupno | wzrost | 328.95 | 324.275 | -1.52% (-15 USD) |
| GLD | CFD | wzrost | 328.95 | 324.275 | -1.51% (-15 USD) |
| GLD | CFD | spadek | 328.95 | 324.275 | +1.33% (+13 USD) |
| TLT | kupno | wzrost | 79.748 | 79.41 | -0.52% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.41 | -0.51% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.41 | +0.33% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.67 | +0.63% (+6 USD) |
| EEM | CFD | wzrost | 56.26 | 56.67 | +0.64% (+6 USD) |
| EEM | CFD | spadek | 56.26 | 56.67 | -0.82% (-8 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 172.16 | +0.44% (+4 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.16 | +0.51% (+5 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.16 | -0.78% (-8 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.66 | +0.27% (+3 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.66 | +0.33% (+3 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.66 | -0.60% (-6 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 751.32 | +0.17% (+2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 751.32 | +0.23% (+2 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 751.32 | -0.50% (-5 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.84 | +3.26% (+33 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.84 | +3.42% (+34 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.84 | -3.89% (-39 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.82 | +5.64% (+56 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.82 | +5.80% (+58 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.82 | -6.27% (-63 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.14 | +1.88% (+19 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.14 | +2.04% (+20 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.14 | -2.51% (-25 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.65 | +1.99% (+20 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.65 | +2.16% (+22 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.65 | -2.63% (-26 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 307.2 | -1.11% (-11 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 307.2 | -0.94% (-9 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 307.2 | +0.48% (+5 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.48 | -1.62% (-16 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.48 | -1.45% (-15 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.48 | +0.99% (+10 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32540.0 | -0.09% (-1 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32540.0 | +0.08% (+1 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32540.0 | -0.54% (-5 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.17 | +1.82% (+18 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.17 | +1.99% (+20 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.17 | -2.46% (-25 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.01 | +2.38% (+24 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.01 | +2.55% (+25 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.01 | -3.01% (-30 PLN) |
- Suma długich w USD: -458
- Suma długich w EUR: +1
- Suma długich w PLN: +100

To nie jest porada inwestycyjna.