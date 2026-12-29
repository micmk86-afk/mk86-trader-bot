# Laboratorium na papierze: stan na 2026-12-29 21:00 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 796, na zysk: 253, na stratę: 543; pozycji, które były na minusie i zamknęły się na plusie: 238.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 82 | 22 / 60 | -2.852% | -5,32…-0,38% | -2.26 | 1% | 22 | -2422 USD, +83 PLN |
| H2 RSI odbicie | 46 | 7 / 39 | -9.742% | -14,52…-4,96% | -4.0 | <1% | 7 | -1455 USD, -732 EUR, -2293 PLN |
| H3 wybicie 20 świec | 164 | 70 / 94 | +1.101% | -1,41…+3,61% | 0.86 | 81% | 67 | -2018 USD, -235 EUR, +4058 PLN |
| H4 kup i sprzedaj naraz | 401 | 130 / 271 | -2.266% | -4,45…-0,08% | -2.04 | 2% | 118 | -9224 USD, -897 EUR, +1036 PLN |
| H5 powrót do średniej | 101 | 24 / 77 | -6.185% | -8,73…-3,64% | -4.76 | <1% | 24 | -2667 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 317 | 121 / 196 | -0.243% | -0,37…-0,12% | -3.78 | <1% | 115 | -592 USD, -42 EUR, -136 PLN |
| kupno | 162 | 30 / 132 | -1.237% | -1,42…-1,05% | -13.11 | <1% | 26 | -2048 USD, -96 EUR, +140 PLN |
| opcja | 317 | 102 / 215 | -5.561% | -8,86…-2,27% | -3.31 | <1% | 97 | -15145 USD, -2460 EUR, -22 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.375% | -0,66…-0,09% | -2.58 | <1% | 0 | -26 USD |
| akcje USA | 12 | 4 / 8 | -0.099% | -0,54…+0,34% | -0.44 | 33% | 1 | -12 USD |
| krypto | 111 | 32 / 79 | -0.640% | -0,82…-0,46% | -6.84 | <1% | 10 | -710 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.771% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 37 | 9 / 28 | -4.730% | -8,99…-0,47% | -2.18 | 1% | 9 | -1750 USD |
| GPW | 133 | 59 / 74 | -0.014% | -6,98…+6,96% | -0.0 | 50% | 47 | -19 PLN |
| akcje USA | 62 | 14 / 48 | -5.928% | -9,58…-2,27% | -3.18 | <1% | 14 | -3675 USD |
| krypto | 519 | 166 / 353 | -2.382% | -3,14…-1,62% | -6.13 | <1% | 163 | -12360 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 155 | 66 / 89 | -0.056% | -0,24…+0,13% | -0.58 | 28% | 64 | +276 USD, -43 EUR, -319 PLN |
| CFD · wzrost | 162 | 55 / 107 | -0.422% | -0,59…-0,26% | -5.03 | <1% | 51 | -868 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 162 | 30 / 132 | -1.237% | -1,42…-1,05% | -13.11 | <1% | 26 | -2048 USD, -96 EUR, +140 PLN |
| opcja · spadek | 155 | 55 / 100 | -8.259% | -11,51…-5,00% | -4.97 | <1% | 54 | -935 USD, -2154 EUR, -9713 PLN |
| opcja · wzrost | 162 | 47 / 115 | -2.979% | -8,61…+2,65% | -1.04 | 15% | 43 | -14210 USD, -305 EUR, +9691 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 70 | 19 / 51 | -2.300% | -4,79…+0,18% | -1.81 | 4% | 19 | -1610 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 4 | 1 / 3 | -9.986% | -26,84…+6,87% | -1.16 | 12% | 1 | -399 USD |
| H2 RSI odbicie · krypto | 24 | 6 / 18 | -4.400% | -7,77…-1,03% | -2.56 | <1% | 6 | -1056 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +10.679% | +1,06…+20,30% | 2.18 | 99% | 27 | +4058 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| H3 wybicie 20 świec · krypto | 95 | 36 / 59 | -1.605% | -2,99…-0,22% | -2.27 | 1% | 36 | -1525 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.043% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.727% | -11,38…+14,83% | 0.26 | 60% | 17 | +1036 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.291% | -10,13…-0,45% | -2.14 | 2% | 10 | -2116 USD |
| H4 kup i sprzedaj naraz · krypto | 256 | 82 / 174 | -2.303% | -3,45…-1,16% | -3.93 | <1% | 79 | -5894 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 74 | 23 / 51 | -3.074% | -4,80…-1,35% | -3.49 | <1% | 23 | -2275 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 33 | 13 / 20 | +6.026% | -19,84…+31,89% | 0.46 | 68% | 10 | -276 USD, +2264 PLN |
| panika | 154 | 41 / 113 | -3.838% | -5,27…-2,40% | -5.24 | <1% | 40 | -2978 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 568 | 191 / 377 | -2.288% | -3,26…-1,31% | -4.59 | <1% | 180 | -12719 USD, -275 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.501% | -12,80…-4,20% | -3.87 | <1% | 8 | -1813 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.910% | -8,14…+2,32% | -1.09 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 65 | 17 / 48 | -2.382% | -5,11…+0,35% | -1.71 | 4% | 17 | -1631 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.703% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 33 | 6 / 27 | -7.861% | -11,98…-3,74% | -3.74 | <1% | 6 | -1191 USD, -1403 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +27.691% | -8,80…+64,19% | 1.49 | 93% | 9 | +2492 PLN |
| H3 wybicie 20 świec · panika | 36 | 7 / 29 | -1.722% | -3,33…-0,11% | -2.1 | 2% | 7 | -219 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 112 | 54 / 58 | +0.400% | -1,40…+2,20% | 0.44 | 67% | 51 | -1421 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.359% | -13,68…-1,04% | -2.28 | 1% | 0 | -377 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 16 | 4 / 12 | +10.022% | -36,52…+56,56% | 0.42 | 66% | 1 | -276 USD, +1879 PLN |
| H4 kup i sprzedaj naraz · panika | 78 | 25 / 53 | -3.680% | -5,75…-1,61% | -3.48 | <1% | 24 | -1803 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 280 | 95 / 185 | -1.878% | -3,38…-0,37% | -2.44 | <1% | 87 | -6119 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 78 | 19 / 59 | -5.182% | -7,44…-2,92% | -4.49 | <1% | 19 | -2356 USD, -1686 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 70 | 0 / 70 | -6.049% | -7,75…-4,34% | -6.95 | <1% | 0 | -3163 USD, -643 EUR, -428 PLN |
| koszty | 100 | 0 / 100 | -2.124% | -2,68…-1,57% | -7.53 | <1% | 0 | -1736 USD, -334 EUR, -55 PLN |
| stop | 356 | 0 / 356 | -9.780% | -11,08…-8,48% | -14.75 | <1% | 0 | -22575 USD, -1700 EUR, -10542 PLN |
| sygnał | 17 | 0 / 17 | -6.370% | -9,63…-3,11% | -3.83 | <1% | 0 | -890 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 62 | 14 / 48 | -5.928% | -9,58…-2,27% | -3.18 | <1% | 14 | -3675 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 27 | +0.082 pkt % | 0.23 | nie |
| H1 przecięcie średnich | kupno | 13 | +0.130 pkt % | 0.43 | nie |
| H1 przecięcie średnich | opcja | 27 | +1.253 pkt % | 0.32 | nie |
| H2 RSI odbicie | CFD | 13 | -0.236 pkt % | -1.89 | nie |
| H2 RSI odbicie | kupno | 7 | -0.429 pkt % | -2.1 | nie |
| H2 RSI odbicie | opcja | 13 | -2.496 pkt % | -1.56 | nie |
| H3 wybicie 20 świec | CFD | 52 | +0.092 pkt % | 0.6 | nie |
| H3 wybicie 20 świec | kupno | 26 | -0.188 pkt % | -1.19 | nie |
| H3 wybicie 20 świec | opcja | 52 | +1.187 pkt % | 0.52 | nie |
| H4 kup i sprzedaj naraz | CFD | 113 | +0.240 pkt % | 1.86 | nie |
| H4 kup i sprzedaj naraz | kupno | 60 | +0.209 pkt % | 1.28 | nie |
| H4 kup i sprzedaj naraz | opcja | 113 | +3.548 pkt % | 2.31 | tak |
| H5 powrót do średniej | CFD | 35 | +0.020 pkt % | 0.08 | nie |
| H5 powrót do średniej | kupno | 16 | -0.289 pkt % | -0.78 | nie |
| H5 powrót do średniej | opcja | 35 | +0.738 pkt % | 0.28 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 47902.2617 | -4.13% (-41 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 47902.2617 | -4.33% (-43 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 47902.2617 | +3.54% (+35 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1533.15 | -3.64% (-36 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1533.15 | -3.84% (-38 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1533.15 | +3.05% (+30 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.96 | -4.02% (-40 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.96 | -4.21% (-42 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.96 | +3.42% (+34 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7463 | -9.00% (-90 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7463 | -9.19% (-92 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7463 | +8.40% (+84 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 457.47 | -2.28% (-23 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 457.47 | -2.47% (-25 USD) |
| BNB-USD | CFD | spadek | 467.17 | 457.47 | +1.68% (+17 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0461 | -8.52% (-85 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0461 | -8.71% (-87 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0461 | +7.92% (+79 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.12 | -1.19% (-12 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.12 | -1.22% (-12 USD) |
| AAPL | CFD | spadek | 346.89 | 343.12 | +0.96% (+10 USD) |
| MSFT | kupno | wzrost | 465.9225 | 461.39 | -1.07% (-11 USD) |
| MSFT | CFD | wzrost | 465.9225 | 461.39 | -1.10% (-11 USD) |
| MSFT | CFD | spadek | 465.9225 | 461.39 | +0.84% (+8 USD) |
| NVDA | kupno | wzrost | 138.655 | 139.8906 | +0.79% (+8 USD) |
| NVDA | CFD | wzrost | 138.655 | 139.8906 | +0.76% (+8 USD) |
| NVDA | CFD | spadek | 138.655 | 139.8906 | -1.02% (-10 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.77 | +0.48% (+5 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.77 | +0.45% (+5 USD) |
| AMZN | CFD | spadek | 272.18 | 273.77 | -0.71% (-7 USD) |
| TSLA | kupno | wzrost | 388.907 | 383.86 | -1.40% (-14 USD) |
| TSLA | CFD | wzrost | 388.907 | 383.86 | -1.43% (-14 USD) |
| TSLA | CFD | spadek | 388.907 | 383.86 | +1.17% (+12 USD) |
| META | kupno | wzrost | 726.67 | 722.14 | -0.72% (-7 USD) |
| META | CFD | wzrost | 726.67 | 722.14 | -0.75% (-8 USD) |
| META | CFD | spadek | 726.67 | 722.14 | +0.49% (+5 USD) |
| JPM | kupno | wzrost | 310.37 | 311.43 | +0.24% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.43 | +0.21% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.43 | -0.47% (-5 USD) |
| XOM | kupno | wzrost | 161.56 | 163.06 | +0.83% (+8 USD) |
| XOM | CFD | wzrost | 161.56 | 163.06 | +0.80% (+8 USD) |
| XOM | CFD | spadek | 161.56 | 163.06 | -1.06% (-11 USD) |
| SPY | kupno | wzrost | 736.57 | 736.24 | -0.14% (-1 USD) |
| SPY | CFD | wzrost | 736.57 | 736.24 | -0.14% (-1 USD) |
| SPY | CFD | spadek | 736.57 | 736.24 | -0.05% (-0 USD) |
| QQQ | kupno | wzrost | 676.042 | 674.5601 | -0.32% (-3 USD) |
| QQQ | CFD | wzrost | 676.042 | 674.5601 | -0.31% (-3 USD) |
| QQQ | CFD | spadek | 676.042 | 674.5601 | +0.13% (+1 USD) |
| IWM | kupno | wzrost | 267.23 | 266.62 | -0.33% (-3 USD) |
| IWM | CFD | wzrost | 267.23 | 266.62 | -0.32% (-3 USD) |
| IWM | CFD | spadek | 267.23 | 266.62 | +0.14% (+1 USD) |
| GLD | kupno | wzrost | 328.95 | 324.445 | -1.47% (-15 USD) |
| GLD | CFD | wzrost | 328.95 | 324.445 | -1.46% (-15 USD) |
| GLD | CFD | spadek | 328.95 | 324.445 | +1.28% (+13 USD) |
| TLT | kupno | wzrost | 79.748 | 79.42 | -0.51% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.42 | -0.50% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.42 | +0.32% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.725 | +0.73% (+7 USD) |
| EEM | CFD | wzrost | 56.26 | 56.725 | +0.74% (+7 USD) |
| EEM | CFD | spadek | 56.26 | 56.725 | -0.92% (-9 USD) |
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
- Suma długich w USD: -436
- Suma długich w EUR: +1
- Suma długich w PLN: +100

To nie jest porada inwestycyjna.