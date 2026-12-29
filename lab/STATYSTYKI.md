# Laboratorium na papierze: stan na 2026-12-29 17:23 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 715, na zysk: 233, na stratę: 482; pozycji, które były na minusie i zamknęły się na plusie: 218.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 77 | 20 / 57 | -3.083% | -5,63…-0,53% | -2.37 | <1% | 20 | -2457 USD, +83 PLN |
| H2 RSI odbicie | 41 | 6 / 35 | -10.322% | -15,61…-5,03% | -3.82 | <1% | 6 | -1206 USD, -732 EUR, -2293 PLN |
| H3 wybicie 20 świec | 164 | 70 / 94 | +1.101% | -1,41…+3,61% | 0.86 | 81% | 67 | -2017 USD, -235 EUR, +4058 PLN |
| H4 kup i sprzedaj naraz | 336 | 114 / 222 | -1.954% | -4,51…+0,60% | -1.5 | 7% | 102 | -6705 USD, -897 EUR, +1036 PLN |
| H5 powrót do średniej | 95 | 23 / 72 | -6.301% | -8,98…-3,62% | -4.61 | <1% | 23 | -2405 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 286 | 107 / 179 | -0.244% | -0,38…-0,11% | -3.54 | <1% | 101 | -520 USD, -42 EUR, -136 PLN |
| kupno | 143 | 30 / 113 | -1.183% | -1,39…-0,98% | -11.36 | <1% | 26 | -1735 USD, -96 EUR, +140 PLN |
| opcja | 286 | 96 / 190 | -5.251% | -8,86…-1,65% | -2.85 | <1% | 91 | -12536 USD, -2460 EUR, -22 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 3 | 0 / 3 | -0.622% | -0,92…-0,33% | -4.11 | <1% | 0 | -19 USD |
| akcje USA | 5 | 2 / 3 | +0.052% | -0,79…+0,90% | 0.12 | 55% | 1 | +3 USD |
| krypto | 103 | 32 / 71 | -0.591% | -0,79…-0,40% | -5.97 | <1% | 10 | -609 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.771% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 15 | 0 / 15 | -10.906% | -17,96…-3,85% | -3.03 | <1% | 0 | -1636 USD |
| GPW | 133 | 59 / 74 | -0.014% | -6,98…+6,96% | -0.0 | 50% | 47 | -19 PLN |
| akcje USA | 29 | 5 / 24 | -7.983% | -14,82…-1,14% | -2.29 | 1% | 5 | -2315 USD |
| krypto | 493 | 164 / 329 | -2.199% | -2,98…-1,42% | -5.54 | <1% | 161 | -10840 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 143 | 55 / 88 | -0.103% | -0,30…+0,10% | -1.02 | 15% | 53 | +214 USD, -43 EUR, -319 PLN |
| CFD · wzrost | 143 | 52 / 91 | -0.385% | -0,56…-0,20% | -4.18 | <1% | 48 | -734 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 143 | 30 / 113 | -1.183% | -1,39…-0,98% | -11.36 | <1% | 26 | -1735 USD, -96 EUR, +140 PLN |
| opcja · spadek | 143 | 49 / 94 | -9.355% | -12,77…-5,94% | -5.37 | <1% | 48 | -1511 USD, -2154 EUR, -9713 PLN |
| opcja · wzrost | 143 | 47 / 96 | -1.147% | -7,44…+5,15% | -0.36 | 36% | 43 | -11025 USD, -305 EUR, +9691 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -14.384% | – | – | – | 0 | -288 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 68 | 17 / 51 | -2.669% | -5,15…-0,19% | -2.11 | 2% | 17 | -1815 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 2 | 0 / 2 | -18.315% | – | – | – | 0 | -366 USD |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -3.999% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +10.679% | +1,06…+20,30% | 2.18 | 99% | 27 | +4058 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| H3 wybicie 20 świec · krypto | 95 | 36 / 59 | -1.605% | -2,99…-0,22% | -2.26 | 1% | 36 | -1525 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 11 | 0 / 11 | -11.537% | -20,29…-2,78% | -2.58 | <1% | 0 | -1269 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.727% | -11,38…+14,83% | 0.26 | 60% | 17 | +1036 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 12 | 3 / 9 | -6.760% | -20,53…+7,01% | -0.96 | 17% | 3 | -811 USD |
| H4 kup i sprzedaj naraz · krypto | 238 | 82 / 156 | -1.943% | -3,14…-0,75% | -3.19 | <1% | 79 | -4625 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 2 | 0 / 2 | -18.477% | – | – | – | 0 | -370 USD |
| H5 powrót do średniej · krypto | 71 | 23 / 48 | -2.867% | -4,60…-1,13% | -3.24 | <1% | 23 | -2036 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 28 | 12 / 16 | +8.086% | -22,39…+38,56% | 0.52 | 70% | 9 | +2264 PLN |
| panika | 143 | 40 / 103 | -3.707% | -5,22…-2,19% | -4.8 | <1% | 39 | -2368 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 518 | 179 / 339 | -2.174% | -3,20…-1,15% | -4.15 | <1% | 168 | -10987 USD, -275 PLN |
| trend wzrostowy | 26 | 2 / 24 | -11.956% | -17,94…-5,97% | -3.92 | <1% | 2 | -1436 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.910% | -8,14…+2,32% | -1.09 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 60 | 15 / 45 | -2.639% | -5,49…+0,21% | -1.82 | 3% | 15 | -1666 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.703% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 30 | 6 / 24 | -7.927% | -12,38…-3,47% | -3.49 | <1% | 6 | -975 USD, -1403 PLN |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +27.691% | -8,80…+64,19% | 1.49 | 93% | 9 | +2492 PLN |
| H3 wybicie 20 świec · panika | 36 | 7 / 29 | -1.722% | -3,33…-0,11% | -2.1 | 2% | 7 | -219 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 112 | 54 / 58 | +0.401% | -1,40…+2,20% | 0.44 | 67% | 51 | -1421 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.359% | -13,68…-1,04% | -2.28 | 1% | 0 | -377 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 11 | 3 / 8 | +17.085% | -51,15…+85,31% | 0.49 | 69% | 0 | +1879 PLN |
| H4 kup i sprzedaj naraz · panika | 67 | 24 / 43 | -3.374% | -5,69…-1,05% | -2.85 | <1% | 23 | -1193 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 241 | 85 / 156 | -1.637% | -3,29…+0,01% | -1.95 | 3% | 77 | -4807 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 17 | 2 / 15 | -13.171% | -21,47…-4,87% | -3.11 | <1% | 2 | -705 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 75 | 19 / 56 | -5.071% | -7,39…-2,75% | -4.29 | <1% | 19 | -2117 USD, -1686 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 56 | 0 / 56 | -5.539% | -7,15…-3,92% | -6.72 | <1% | 0 | -2031 USD, -643 EUR, -428 PLN |
| koszty | 83 | 0 / 83 | -1.839% | -2,36…-1,32% | -6.94 | <1% | 0 | -1138 USD, -334 EUR, -55 PLN |
| stop | 329 | 0 / 329 | -9.937% | -11,31…-8,56% | -14.16 | <1% | 0 | -20451 USD, -1700 EUR, -10542 PLN |
| sygnał | 14 | 0 / 14 | -6.520% | -10,14…-2,90% | -3.53 | <1% | 0 | -720 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 29 | 5 / 24 | -7.983% | -14,82…-1,14% | -2.29 | 1% | 5 | -2315 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 29 | +0.176 pkt % | 0.5 | nie |
| H1 przecięcie średnich | kupno | 14 | +0.124 pkt % | 0.45 | nie |
| H1 przecięcie średnich | opcja | 29 | +1.997 pkt % | 0.51 | nie |
| H2 RSI odbicie | CFD | 12 | -0.275 pkt % | -1.97 | nie |
| H2 RSI odbicie | kupno | 6 | -0.539 pkt % | -2.32 | nie |
| H2 RSI odbicie | opcja | 12 | -2.816 pkt % | -1.59 | nie |
| H3 wybicie 20 świec | CFD | 54 | +0.107 pkt % | 0.73 | nie |
| H3 wybicie 20 świec | kupno | 27 | -0.172 pkt % | -1.13 | nie |
| H3 wybicie 20 świec | opcja | 54 | +1.373 pkt % | 0.62 | nie |
| H4 kup i sprzedaj naraz | CFD | 106 | +0.318 pkt % | 2.35 | tak |
| H4 kup i sprzedaj naraz | kupno | 53 | +0.237 pkt % | 1.28 | nie |
| H4 kup i sprzedaj naraz | opcja | 106 | +4.474 pkt % | 2.79 | tak |
| H5 powrót do średniej | CFD | 33 | +0.110 pkt % | 0.44 | nie |
| H5 powrót do średniej | kupno | 15 | -0.260 pkt % | -0.66 | nie |
| H5 powrót do średniej | opcja | 33 | +1.574 pkt % | 0.59 | nie |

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
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 48141.9219 | -3.65% (-37 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48141.9219 | -3.85% (-38 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48141.9219 | +3.06% (+31 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1541.3199 | -3.13% (-31 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1541.3199 | -3.32% (-33 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1541.3199 | +2.54% (+25 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.51 | -3.12% (-31 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.51 | -3.31% (-33 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.51 | +2.53% (+25 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7501 | -8.53% (-85 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7501 | -8.73% (-87 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7501 | +7.94% (+79 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 458.19 | -2.12% (-21 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 458.19 | -2.31% (-23 USD) |
| BNB-USD | CFD | spadek | 467.17 | 458.19 | +1.53% (+15 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0461 | -8.52% (-85 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0461 | -8.71% (-87 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0461 | +7.93% (+79 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.97 | -0.94% (-9 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.97 | -0.97% (-10 USD) |
| AAPL | CFD | spadek | 346.89 | 343.97 | +0.72% (+7 USD) |
| MSFT | kupno | wzrost | 465.9225 | 461.67 | -1.01% (-10 USD) |
| MSFT | CFD | wzrost | 465.9225 | 461.67 | -1.04% (-10 USD) |
| MSFT | CFD | spadek | 465.9225 | 461.67 | +0.79% (+8 USD) |
| NVDA | kupno | wzrost | 138.655 | 141.065 | +1.64% (+16 USD) |
| NVDA | CFD | wzrost | 138.655 | 141.065 | +1.61% (+16 USD) |
| NVDA | CFD | spadek | 138.655 | 141.065 | -1.86% (-19 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.1627 | +0.26% (+3 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.1627 | +0.24% (+2 USD) |
| AMZN | CFD | spadek | 272.18 | 273.1627 | -0.49% (-5 USD) |
| TSLA | kupno | wzrost | 388.907 | 385.33 | -1.02% (-10 USD) |
| TSLA | CFD | wzrost | 388.907 | 385.33 | -1.05% (-10 USD) |
| TSLA | CFD | spadek | 388.907 | 385.33 | +0.79% (+8 USD) |
| META | kupno | wzrost | 726.67 | 726.25 | -0.16% (-2 USD) |
| META | CFD | wzrost | 726.67 | 726.25 | -0.18% (-2 USD) |
| META | CFD | spadek | 726.67 | 726.25 | -0.07% (-1 USD) |
| JPM | kupno | wzrost | 310.37 | 311.08 | +0.13% (+1 USD) |
| JPM | CFD | wzrost | 310.37 | 311.08 | +0.10% (+1 USD) |
| JPM | CFD | spadek | 310.37 | 311.08 | -0.35% (-4 USD) |
| XOM | kupno | wzrost | 161.56 | 162.75 | +0.64% (+6 USD) |
| XOM | CFD | wzrost | 161.56 | 162.75 | +0.61% (+6 USD) |
| XOM | CFD | spadek | 161.56 | 162.75 | -0.86% (-9 USD) |
| SPY | kupno | wzrost | 736.57 | 736.58 | -0.10% (-1 USD) |
| SPY | CFD | wzrost | 736.57 | 736.58 | -0.08% (-1 USD) |
| SPY | CFD | spadek | 736.57 | 736.58 | -0.09% (-1 USD) |
| QQQ | kupno | wzrost | 676.042 | 677.42 | +0.10% (+1 USD) |
| QQQ | CFD | wzrost | 676.042 | 677.42 | +0.12% (+1 USD) |
| QQQ | CFD | spadek | 676.042 | 677.42 | -0.29% (-3 USD) |
| IWM | kupno | wzrost | 267.23 | 266.55 | -0.35% (-4 USD) |
| IWM | CFD | wzrost | 267.23 | 266.55 | -0.34% (-3 USD) |
| IWM | CFD | spadek | 267.23 | 266.55 | +0.17% (+2 USD) |
| GLD | kupno | wzrost | 328.95 | 325.73 | -1.08% (-11 USD) |
| GLD | CFD | wzrost | 328.95 | 325.73 | -1.06% (-11 USD) |
| GLD | CFD | spadek | 328.95 | 325.73 | +0.89% (+9 USD) |
| TLT | kupno | wzrost | 79.748 | 79.405 | -0.53% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.405 | -0.52% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.405 | +0.34% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.845 | +0.94% (+9 USD) |
| EEM | CFD | wzrost | 56.26 | 56.845 | +0.95% (+10 USD) |
| EEM | CFD | spadek | 56.26 | 56.845 | -1.13% (-11 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 172.28 | +0.51% (+5 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.28 | +0.58% (+6 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.28 | -0.85% (-8 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.715 | +0.31% (+3 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.715 | +0.37% (+4 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.715 | -0.64% (-6 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 751.82 | +0.24% (+2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 751.82 | +0.30% (+3 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 751.82 | -0.57% (-6 EUR) |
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
- Suma długich w USD: -383
- Suma długich w EUR: +3
- Suma długich w PLN: +100

To nie jest porada inwestycyjna.