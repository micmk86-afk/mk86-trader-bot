# Laboratorium na papierze: stan na 2026-12-29 21:41 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 811, na zysk: 257, na stratę: 554; pozycji, które były na minusie i zamknęły się na plusie: 242.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 85 | 22 / 63 | -2.826% | -5,20…-0,45% | -2.33 | <1% | 22 | -2485 USD, +83 PLN |
| H2 RSI odbicie | 46 | 7 / 39 | -9.741% | -14,52…-4,96% | -4.0 | <1% | 7 | -1455 USD, -732 EUR, -2293 PLN |
| H3 wybicie 20 świec | 174 | 72 / 102 | +0.998% | -1,39…+3,39% | 0.82 | 79% | 69 | -2087 USD, -235 EUR, +4058 PLN |
| H4 kup i sprzedaj naraz | 401 | 130 / 271 | -2.230% | -4,41…-0,05% | -2.0 | 2% | 118 | -9082 USD, -897 EUR, +1036 PLN |
| H5 powrót do średniej | 103 | 26 / 77 | -5.954% | -8,47…-3,44% | -4.63 | <1% | 26 | -2552 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 323 | 123 / 200 | -0.233% | -0,36…-0,11% | -3.69 | <1% | 117 | -575 USD, -42 EUR, -136 PLN |
| kupno | 165 | 30 / 135 | -1.241% | -1,42…-1,06% | -13.37 | <1% | 26 | -2092 USD, -96 EUR, +140 PLN |
| opcja | 323 | 104 / 219 | -5.410% | -8,65…-2,17% | -3.27 | <1% | 99 | -14994 USD, -2460 EUR, -22 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.376% | -0,66…-0,09% | -2.59 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 113 | 32 / 81 | -0.639% | -0,82…-0,46% | -6.94 | <1% | 10 | -722 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.771% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 41 | 11 / 30 | -4.002% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 133 | 59 / 74 | -0.014% | -6,98…+6,96% | -0.0 | 50% | 47 | -19 PLN |
| akcje USA | 65 | 14 / 51 | -5.827% | -9,32…-2,33% | -3.27 | <1% | 14 | -3787 USD |
| krypto | 527 | 168 / 359 | -2.321% | -3,07…-1,57% | -6.04 | <1% | 165 | -12233 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 158 | 68 / 90 | -0.034% | -0,22…+0,15% | -0.36 | 36% | 66 | +309 USD, -43 EUR, -319 PLN |
| CFD · wzrost | 165 | 55 / 110 | -0.424% | -0,59…-0,26% | -5.14 | <1% | 51 | -884 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 165 | 30 / 135 | -1.241% | -1,42…-1,06% | -13.37 | <1% | 26 | -2092 USD, -96 EUR, +140 PLN |
| opcja · spadek | 158 | 57 / 101 | -7.835% | -11,06…-4,61% | -4.77 | <1% | 56 | -512 USD, -2154 EUR, -9713 PLN |
| opcja · wzrost | 165 | 47 / 118 | -3.089% | -8,62…+2,44% | -1.1 | 14% | 43 | -14482 USD, -305 EUR, +9691 PLN |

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
| H2 RSI odbicie · akcje USA | 4 | 1 / 3 | -9.986% | -26,84…+6,87% | -1.16 | 12% | 1 | -399 USD |
| H2 RSI odbicie · krypto | 24 | 6 / 18 | -4.398% | -7,77…-1,03% | -2.56 | <1% | 6 | -1056 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +10.679% | +1,06…+20,30% | 2.18 | 99% | 27 | +4058 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.763% | -8,04…+0,51% | -1.72 | 4% | 2 | -527 USD |
| H3 wybicie 20 świec · krypto | 98 | 36 / 62 | -1.622% | -3,00…-0,24% | -2.3 | 1% | 36 | -1590 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.044% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.727% | -11,38…+14,83% | 0.26 | 60% | 17 | +1036 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.288% | -10,13…-0,45% | -2.14 | 2% | 10 | -2115 USD |
| H4 kup i sprzedaj naraz · krypto | 256 | 82 / 174 | -2.248% | -3,39…-1,10% | -3.85 | <1% | 79 | -5754 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 76 | 25 / 51 | -2.843% | -4,56…-1,13% | -3.25 | <1% | 25 | -2161 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 33 | 13 / 20 | +6.026% | -19,84…+31,89% | 0.46 | 68% | 10 | -276 USD, +2264 PLN |
| panika | 154 | 41 / 113 | -3.840% | -5,28…-2,40% | -5.23 | <1% | 40 | -2980 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 583 | 195 / 388 | -2.207% | -3,16…-1,25% | -4.53 | <1% | 184 | -12594 USD, -275 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.497% | -12,80…-4,20% | -3.87 | <1% | 8 | -1811 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 68 | 17 / 51 | -2.368% | -4,97…+0,23% | -1.79 | 4% | 17 | -1694 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.708% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 33 | 6 / 27 | -7.859% | -11,98…-3,74% | -3.74 | <1% | 6 | -1191 USD, -1403 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +27.691% | -8,80…+64,19% | 1.49 | 93% | 9 | +2492 PLN |
| H3 wybicie 20 świec · panika | 36 | 7 / 29 | -1.738% | -3,36…-0,12% | -2.1 | 2% | 7 | -225 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 122 | 56 / 66 | +0.314% | -1,39…+2,02% | 0.36 | 64% | 53 | -1486 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 16 | 4 / 12 | +10.023% | -36,52…+56,56% | 0.42 | 66% | 1 | -276 USD, +1879 PLN |
| H4 kup i sprzedaj naraz · panika | 78 | 25 / 53 | -3.677% | -5,76…-1,60% | -3.46 | <1% | 24 | -1801 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 280 | 95 / 185 | -1.828% | -3,33…-0,32% | -2.38 | <1% | 87 | -5980 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 80 | 21 / 59 | -4.912% | -7,15…-2,67% | -4.3 | <1% | 21 | -2244 USD, -1686 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 77 | 0 / 77 | -5.893% | -7,48…-4,31% | -7.3 | <1% | 0 | -3467 USD, -643 EUR, -428 PLN |
| koszty | 100 | 0 / 100 | -2.119% | -2,67…-1,57% | -7.52 | <1% | 0 | -1731 USD, -334 EUR, -55 PLN |
| stop | 360 | 0 / 360 | -9.702% | -10,99…-8,42% | -14.78 | <1% | 0 | -22686 USD, -1700 EUR, -10542 PLN |
| sygnał | 17 | 0 / 17 | -5.699% | -8,84…-2,56% | -3.56 | <1% | 0 | -776 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 65 | 14 / 51 | -5.827% | -9,32…-2,33% | -3.27 | <1% | 14 | -3787 USD |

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
| H3 wybicie 20 świec | CFD | 55 | +0.121 pkt % | 0.78 | nie |
| H3 wybicie 20 świec | kupno | 27 | -0.211 pkt % | -1.33 | nie |
| H3 wybicie 20 świec | opcja | 55 | +0.380 pkt % | 0.16 | nie |
| H4 kup i sprzedaj naraz | CFD | 119 | +0.257 pkt % | 2.11 | tak |
| H4 kup i sprzedaj naraz | kupno | 63 | +0.196 pkt % | 1.25 | nie |
| H4 kup i sprzedaj naraz | opcja | 119 | +3.847 pkt % | 2.62 | tak |
| H5 powrót do średniej | CFD | 36 | +0.062 pkt % | 0.25 | nie |
| H5 powrót do średniej | kupno | 16 | -0.287 pkt % | -0.77 | nie |
| H5 powrót do średniej | opcja | 36 | +1.172 pkt % | 0.45 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 47900.9102 | -4.13% (-41 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 47900.9102 | -4.33% (-43 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 47900.9102 | +3.53% (+35 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1533.15 | -3.63% (-36 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1533.15 | -3.83% (-38 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1533.15 | +3.04% (+30 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.96 | -4.02% (-40 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.96 | -4.21% (-42 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.96 | +3.42% (+34 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7464 | -8.98% (-90 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7464 | -9.17% (-92 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7464 | +8.38% (+84 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 457.47 | -2.33% (-23 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 457.47 | -2.53% (-25 USD) |
| BNB-USD | CFD | spadek | 467.44 | 457.47 | +1.74% (+17 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0461 | -8.52% (-85 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0461 | -8.71% (-87 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0461 | +7.92% (+79 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.41 | -1.10% (-11 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.41 | -1.13% (-11 USD) |
| AAPL | CFD | spadek | 346.89 | 343.41 | +0.87% (+9 USD) |
| MSFT | kupno | wzrost | 465.9225 | 461.84 | -0.98% (-10 USD) |
| MSFT | CFD | wzrost | 465.9225 | 461.84 | -1.01% (-10 USD) |
| MSFT | CFD | spadek | 465.9225 | 461.84 | +0.74% (+7 USD) |
| NVDA | kupno | wzrost | 137.878 | 140.1 | +1.51% (+15 USD) |
| NVDA | CFD | wzrost | 137.878 | 140.1 | +1.48% (+15 USD) |
| NVDA | CFD | spadek | 137.878 | 140.1 | -1.74% (-17 USD) |
| AMZN | kupno | wzrost | 272.18 | 274.01 | +0.57% (+6 USD) |
| AMZN | CFD | wzrost | 272.18 | 274.01 | +0.54% (+5 USD) |
| AMZN | CFD | spadek | 272.18 | 274.01 | -0.80% (-8 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.08 | -1.34% (-13 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.08 | -1.37% (-14 USD) |
| TSLA | CFD | spadek | 388.907 | 384.08 | +1.11% (+11 USD) |
| META | kupno | wzrost | 726.67 | 721.95 | -0.75% (-8 USD) |
| META | CFD | wzrost | 726.67 | 721.95 | -0.78% (-8 USD) |
| META | CFD | spadek | 726.67 | 721.95 | +0.52% (+5 USD) |
| JPM | kupno | wzrost | 310.37 | 311.19 | +0.16% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.19 | +0.13% (+1 USD) |
| JPM | CFD | spadek | 310.37 | 311.19 | -0.40% (-4 USD) |
| XOM | kupno | wzrost | 161.3 | 162.84 | +0.85% (+9 USD) |
| XOM | CFD | wzrost | 161.3 | 162.84 | +0.82% (+8 USD) |
| XOM | CFD | spadek | 161.3 | 162.84 | -1.09% (-11 USD) |
| SPY | kupno | wzrost | 736.55 | 736.25 | -0.14% (-1 USD) |
| SPY | CFD | wzrost | 736.55 | 736.25 | -0.13% (-1 USD) |
| SPY | CFD | spadek | 736.55 | 736.25 | -0.05% (-1 USD) |
| QQQ | kupno | wzrost | 676.042 | 674.6615 | -0.30% (-3 USD) |
| QQQ | CFD | wzrost | 676.042 | 674.6615 | -0.30% (-3 USD) |
| QQQ | CFD | spadek | 676.042 | 674.6615 | +0.11% (+1 USD) |
| IWM | kupno | wzrost | 267.23 | 266.57 | -0.35% (-3 USD) |
| IWM | CFD | wzrost | 267.23 | 266.57 | -0.34% (-3 USD) |
| IWM | CFD | spadek | 267.23 | 266.57 | +0.16% (+2 USD) |
| GLD | kupno | wzrost | 328.95 | 324.25 | -1.53% (-15 USD) |
| GLD | CFD | wzrost | 328.95 | 324.25 | -1.52% (-15 USD) |
| GLD | CFD | spadek | 328.95 | 324.25 | +1.34% (+13 USD) |
| TLT | kupno | wzrost | 79.748 | 79.445 | -0.48% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.445 | -0.47% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.445 | +0.29% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.73 | +0.74% (+7 USD) |
| EEM | CFD | wzrost | 56.26 | 56.73 | +0.74% (+7 USD) |
| EEM | CFD | spadek | 56.26 | 56.73 | -0.93% (-9 USD) |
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
- Suma długich w USD: -427
- Suma długich w EUR: +1
- Suma długich w PLN: +100

To nie jest porada inwestycyjna.