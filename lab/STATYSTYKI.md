# Laboratorium na papierze: stan na 2026-12-28 15:32 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 427, na zysk: 130, na stratę: 297; pozycji, które były na minusie i zamknęły się na plusie: 121.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 56 | 17 / 39 | -1.463% | -4,21…+1,28% | -1.05 | 15% | 17 | -626 USD, -193 PLN |
| H2 RSI odbicie | 19 | 1 / 18 | -7.974% | -12,29…-3,66% | -3.62 | <1% | 1 | -1005 USD, -510 PLN |
| H3 wybicie 20 świec | 90 | 28 / 62 | -1.791% | -3,48…-0,10% | -2.08 | 2% | 28 | -1578 USD, -172 EUR, +138 PLN |
| H4 kup i sprzedaj naraz | 201 | 69 / 132 | -0.614% | -4,50…+3,27% | -0.31 | 38% | 60 | -3217 USD, +1983 PLN |
| H5 powrót do średniej | 61 | 15 / 46 | -3.866% | -5,91…-1,82% | -3.7 | <1% | 15 | -1843 USD, -515 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 170 | 64 / 106 | -0.238% | -0,42…-0,05% | -2.5 | <1% | 60 | -303 USD, -2 EUR, -100 PLN |
| kupno | 87 | 10 / 77 | -1.540% | -1,76…-1,32% | -13.71 | <1% | 8 | -1328 USD, -35 EUR, +23 PLN |
| opcja | 170 | 56 / 114 | -3.408% | -8,25…+1,44% | -1.38 | 8% | 53 | -6639 USD, -135 EUR, +980 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| krypto | 79 | 22 / 57 | -0.681% | -0,89…-0,47% | -6.48 | <1% | 6 | -538 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.908% | -3,36…-0,46% | -2.58 | <1% | 0 | -172 EUR |
| GPW | 39 | 12 / 27 | +2.315% | -17,09…+21,71% | 0.23 | 59% | 6 | +903 PLN |
| krypto | 379 | 118 / 261 | -2.182% | -3,09…-1,27% | -4.71 | <1% | 115 | -8270 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 83 | 42 / 41 | +0.224% | -0,06…+0,51% | 1.54 | 94% | 40 | +318 USD, -132 PLN |
| CFD · wzrost | 87 | 22 / 65 | -0.679% | -0,89…-0,47% | -6.45 | <1% | 20 | -621 USD, -2 EUR, +32 PLN |
| kupno · wzrost | 87 | 10 / 77 | -1.540% | -1,76…-1,32% | -13.71 | <1% | 8 | -1328 USD, -35 EUR, +23 PLN |
| opcja · spadek | 83 | 37 / 46 | -1.980% | -5,98…+2,02% | -0.97 | 17% | 36 | +1850 USD, -3493 PLN |
| opcja · wzrost | 87 | 19 / 68 | -4.771% | -13,45…+3,91% | -1.08 | 14% | 17 | -8489 USD, -135 EUR, +4473 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.666% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie · GPW | 4 | 0 / 4 | -12.742% | -26,18…+0,69% | -1.86 | 3% | 0 | -510 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.703% | -10,93…-2,47% | -3.1 | <1% | 1 | -1005 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.908% | -3,36…-0,46% | -2.58 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · GPW | 6 | 3 / 3 | +2.294% | -12,52…+17,11% | 0.3 | 62% | 3 | +138 PLN |
| H3 wybicie 20 świec · krypto | 75 | 25 / 50 | -2.104% | -3,78…-0,43% | -2.46 | <1% | 25 | -1578 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.620% | -23,88…+41,12% | 0.52 | 70% | 3 | +1983 PLN |
| H4 kup i sprzedaj naraz · krypto | 178 | 60 / 118 | -1.807% | -3,22…-0,39% | -2.51 | <1% | 57 | -3217 USD |
| H5 powrót do średniej · GPW | 4 | 0 / 4 | -12.867% | -26,45…+0,71% | -1.86 | 3% | 0 | -515 PLN |
| H5 powrót do średniej · krypto | 57 | 15 / 42 | -3.234% | -5,16…-1,31% | -3.3 | <1% | 15 | -1843 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| panika | 80 | 23 / 57 | -2.656% | -4,51…-0,80% | -2.81 | <1% | 22 | -1711 USD, -172 EUR, -242 PLN |
| trend spadkowy | 340 | 104 / 236 | -2.307% | -3,39…-1,23% | -4.19 | <1% | 99 | -6559 USD, -1286 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.847% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.873% | -7,99…+4,24% | -0.6 | 27% | 5 | -225 USD |
| H1 przecięcie średnich · trend spadkowy | 44 | 12 / 32 | -1.351% | -4,45…+1,75% | -0.85 | 20% | 12 | -401 USD, -193 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.707% | -18,77…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 16 | 1 / 15 | -8.024% | -12,87…-3,18% | -3.25 | <1% | 1 | -774 USD, -510 PLN |
| H3 wybicie 20 świec · panika | 22 | 3 / 19 | -3.006% | -5,71…-0,30% | -2.18 | 1% | 3 | -247 USD, -172 EUR, -242 PLN |
| H3 wybicie 20 świec · trend spadkowy | 68 | 25 / 43 | -1.398% | -3,45…+0,66% | -1.33 | 9% | 25 | -1331 USD, +380 PLN |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 35 | 13 / 22 | -1.921% | -4,91…+1,07% | -1.26 | 10% | 12 | -672 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 159 | 53 / 106 | -1.883% | -3,60…-0,16% | -2.15 | 2% | 48 | -2545 USD, -448 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.847% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.192% | -9,35…+0,97% | -1.59 | 6% | 2 | -335 USD |
| H5 powrót do średniej · trend spadkowy | 53 | 13 / 40 | -3.817% | -6,06…-1,58% | -3.34 | <1% | 13 | -1508 USD, -515 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 24 | 0 / 24 | -5.387% | -7,60…-3,17% | -4.77 | <1% | 0 | -1218 USD, -75 EUR |
| koszty | 52 | 0 / 52 | -1.805% | -2,48…-1,13% | -5.24 | <1% | 0 | -842 USD, -97 EUR |
| stop | 209 | 0 / 209 | -7.951% | -9,24…-6,66% | -12.08 | <1% | 0 | -12943 USD, -3674 PLN |
| sygnał | 12 | 0 / 12 | -5.807% | -9,73…-1,89% | -2.9 | <1% | 0 | -504 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 18 | +0.553 pkt % | 1.61 | nie |
| H1 przecięcie średnich | kupno | 5 | +0.353 pkt % | 1.19 | nie |
| H1 przecięcie średnich | opcja | 18 | +6.394 pkt % | 1.54 | nie |
| H2 RSI odbicie | CFD | 6 | -0.027 pkt % | -0.1 | nie |
| H2 RSI odbicie | kupno | 5 | +0.004 pkt % | 0.01 | nie |
| H2 RSI odbicie | opcja | 6 | -1.411 pkt % | -0.57 | nie |
| H3 wybicie 20 świec | CFD | 28 | +0.337 pkt % | 1.33 | nie |
| H3 wybicie 20 świec | kupno | 11 | -0.028 pkt % | -0.12 | nie |
| H3 wybicie 20 świec | opcja | 28 | +3.538 pkt % | 1.32 | nie |
| H4 kup i sprzedaj naraz | CFD | 62 | +0.224 pkt % | 1.15 | nie |
| H4 kup i sprzedaj naraz | kupno | 33 | -0.053 pkt % | -0.23 | nie |
| H4 kup i sprzedaj naraz | opcja | 62 | +3.196 pkt % | 1.52 | nie |
| H5 powrót do średniej | CFD | 20 | +0.141 pkt % | 0.45 | nie |
| H5 powrót do średniej | kupno | 13 | +0.043 pkt % | 0.1 | nie |
| H5 powrót do średniej | opcja | 20 | +0.866 pkt % | 0.26 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **bez znaczenia**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 48480.8008 | -2.97% (-30 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48480.8008 | -3.13% (-31 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48480.8008 | +2.40% (+24 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1537.67 | -3.35% (-33 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1537.67 | -3.51% (-35 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1537.67 | +2.78% (+28 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.95 | -4.03% (-40 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.95 | -4.20% (-42 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.95 | +3.47% (+35 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7637 | -6.86% (-69 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7637 | -7.03% (-70 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7637 | +6.30% (+63 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 457.48 | -2.33% (-23 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 457.48 | -2.50% (-25 USD) |
| BNB-USD | CFD | spadek | 467.44 | 457.48 | +1.77% (+18 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0471 | -6.43% (-64 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0471 | -6.59% (-66 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0471 | +5.86% (+59 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.8832 | -0.97% (-10 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.8832 | -0.97% (-10 USD) |
| AAPL | CFD | spadek | 346.89 | 343.8832 | +0.77% (+8 USD) |
| MSFT | kupno | wzrost | 465.9225 | 465.0 | -0.30% (-3 USD) |
| MSFT | CFD | wzrost | 465.9225 | 465.0 | -0.30% (-3 USD) |
| MSFT | CFD | spadek | 465.9225 | 465.0 | +0.10% (+1 USD) |
| NVDA | kupno | wzrost | 137.878 | 139.825 | +1.31% (+13 USD) |
| NVDA | CFD | wzrost | 137.878 | 139.825 | +1.31% (+13 USD) |
| NVDA | CFD | spadek | 137.878 | 139.825 | -1.51% (-15 USD) |
| AMZN | kupno | wzrost | 272.18 | 274.755 | +0.85% (+8 USD) |
| AMZN | CFD | wzrost | 272.18 | 274.755 | +0.85% (+8 USD) |
| AMZN | CFD | spadek | 272.18 | 274.755 | -1.05% (-10 USD) |
| TSLA | kupno | wzrost | 388.907 | 381.27 | -2.06% (-21 USD) |
| TSLA | CFD | wzrost | 388.907 | 381.27 | -2.06% (-21 USD) |
| TSLA | CFD | spadek | 388.907 | 381.27 | +1.86% (+19 USD) |
| META | kupno | wzrost | 726.67 | 729.03 | +0.22% (+2 USD) |
| META | CFD | wzrost | 726.67 | 729.03 | +0.22% (+2 USD) |
| META | CFD | spadek | 726.67 | 729.03 | -0.42% (-4 USD) |
| JPM | kupno | wzrost | 310.37 | 311.39 | +0.23% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.39 | +0.23% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.39 | -0.43% (-4 USD) |
| XOM | kupno | wzrost | 161.3 | 160.58 | -0.55% (-5 USD) |
| XOM | CFD | wzrost | 161.3 | 160.58 | -0.55% (-5 USD) |
| XOM | CFD | spadek | 161.3 | 160.58 | +0.35% (+3 USD) |
| SPY | kupno | wzrost | 736.55 | 737.32 | +0.00% (+0 USD) |
| SPY | CFD | wzrost | 736.55 | 737.32 | +0.04% (+0 USD) |
| SPY | CFD | spadek | 736.55 | 737.32 | -0.16% (-2 USD) |
| QQQ | kupno | wzrost | 676.042 | 676.31 | -0.06% (-1 USD) |
| QQQ | CFD | wzrost | 676.042 | 676.31 | -0.02% (-0 USD) |
| QQQ | CFD | spadek | 676.042 | 676.31 | -0.10% (-1 USD) |
| IWM | kupno | wzrost | 267.23 | 268.085 | +0.22% (+2 USD) |
| IWM | CFD | wzrost | 267.23 | 268.085 | +0.26% (+3 USD) |
| IWM | CFD | spadek | 267.23 | 268.085 | -0.38% (-4 USD) |
| GLD | kupno | wzrost | 328.95 | 328.7124 | -0.17% (-2 USD) |
| GLD | CFD | wzrost | 328.95 | 328.7124 | -0.13% (-1 USD) |
| GLD | CFD | spadek | 328.95 | 328.7124 | +0.01% (+0 USD) |
| TLT | kupno | wzrost | 79.748 | 79.67 | -0.20% (-2 USD) |
| TLT | CFD | wzrost | 79.748 | 79.67 | -0.16% (-2 USD) |
| TLT | CFD | spadek | 79.748 | 79.67 | +0.04% (+0 USD) |
| EEM | kupno | wzrost | 56.26 | 56.46 | +0.26% (+3 USD) |
| EEM | CFD | wzrost | 56.26 | 56.46 | +0.30% (+3 USD) |
| EEM | CFD | spadek | 56.26 | 56.46 | -0.42% (-4 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.42 | +0.01% (+0 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.42 | +0.10% (+1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.42 | -0.32% (-3 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.23 | -0.06% (-1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.23 | +0.03% (+0 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.23 | -0.25% (-2 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 749.12 | -0.13% (-1 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 749.12 | -0.03% (-0 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 749.12 | -0.18% (-2 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 107.08 | +1.58% (+16 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 107.08 | +1.77% (+18 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 107.08 | -2.19% (-22 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 128.96 | +2.55% (+26 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 128.96 | +2.75% (+27 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 128.96 | -3.16% (-32 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.42 | +0.81% (+8 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.42 | +1.01% (+10 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.42 | -1.42% (-14 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 237.45 | +0.21% (+2 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 237.45 | +0.41% (+4 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 237.45 | -0.82% (-8 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.5 | -1.34% (-13 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.5 | -1.14% (-11 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.5 | +0.73% (+7 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.88 | -1.09% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.88 | -0.90% (-9 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.88 | +0.48% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32420.0 | -0.46% (-5 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32420.0 | -0.27% (-3 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32420.0 | -0.14% (-1 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.65 | +0.43% (+4 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.65 | +0.62% (+6 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.65 | -1.04% (-10 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.51 | +0.63% (+6 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.51 | +0.82% (+8 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.51 | -1.23% (-12 PLN) |
- Suma długich w USD: -339
- Suma długich w EUR: -8
- Suma długich w PLN: -4

To nie jest porada inwestycyjna.