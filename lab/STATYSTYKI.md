# Laboratorium na papierze: stan na 2026-12-29 12:19 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 626, na zysk: 199, na stratę: 427; pozycji, które były na minusie i zamknęły się na plusie: 184.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 70 | 20 / 50 | -2.345% | -4,93…+0,24% | -1.78 | 4% | 20 | -1724 USD, +83 PLN |
| H2 RSI odbicie | 37 | 6 / 31 | -9.635% | -15,21…-4,06% | -3.39 | <1% | 6 | -840 USD, -732 EUR, -1993 PLN |
| H3 wybicie 20 świec | 132 | 52 / 80 | +0.277% | -2,61…+3,17% | 0.19 | 58% | 49 | -2166 USD, -171 EUR, +2703 PLN |
| H4 kup i sprzedaj naraz | 296 | 98 / 198 | -1.630% | -4,42…+1,16% | -1.15 | 13% | 86 | -5086 USD, -897 EUR, +1157 PLN |
| H5 powrót do średniej | 89 | 23 / 66 | -5.668% | -8,36…-2,97% | -4.12 | <1% | 23 | -2036 USD, -732 EUR, -2276 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 249 | 93 / 156 | -0.250% | -0,40…-0,10% | -3.36 | <1% | 87 | -448 USD, -43 EUR, -133 PLN |
| kupno | 128 | 23 / 105 | -1.284% | -1,49…-1,07% | -12.03 | <1% | 19 | -1667 USD, -65 EUR, +89 PLN |
| opcja | 249 | 83 / 166 | -5.020% | -8,96…-1,08% | -2.5 | <1% | 78 | -9737 USD, -2426 EUR, -336 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 6 | 1 / 5 | -0.080% | -0,18…+0,02% | -1.58 | 6% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 102 | 32 / 70 | -0.586% | -0,78…-0,39% | -5.87 | <1% | 10 | -598 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 36 | 3 / 33 | -7.037% | -10,45…-3,62% | -4.04 | <1% | 3 | -2534 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 100 | 41 / 59 | -0.380% | -9,38…+8,62% | -0.08 | 47% | 29 | -380 PLN |
| akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| krypto | 472 | 153 / 319 | -2.306% | -3,11…-1,50% | -5.64 | <1% | 150 | -10882 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 121 | 49 / 72 | -0.022% | -0,24…+0,20% | -0.2 | 42% | 47 | +268 USD, -43 EUR, -251 PLN |
| CFD · wzrost | 128 | 44 / 84 | -0.466% | -0,66…-0,28% | -4.84 | <1% | 40 | -716 USD, +0 EUR, +119 PLN |
| kupno · wzrost | 128 | 23 / 105 | -1.284% | -1,49…-1,07% | -12.03 | <1% | 19 | -1667 USD, -65 EUR, +89 PLN |
| opcja · spadek | 121 | 44 / 77 | -7.889% | -11,64…-4,14% | -4.13 | <1% | 43 | +644 USD, -2154 EUR, -8035 PLN |
| opcja · wzrost | 128 | 39 / 89 | -2.307% | -9,08…+4,46% | -0.67 | 25% | 35 | -10381 USD, -271 EUR, +7699 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · krypto | 63 | 17 / 46 | -2.385% | -5,01…+0,24% | -1.78 | 4% | 17 | -1503 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 10 | 0 / 10 | -19.928% | -36,80…-3,05% | -2.31 | 1% | 0 | -1993 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -3.999% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.902% | -3,35…-0,46% | -2.58 | <1% | 0 | -171 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 21 | 18 / 3 | +12.872% | -3,25…+28,99% | 1.57 | 94% | 15 | +2703 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| H3 wybicie 20 świec · krypto | 89 | 32 / 57 | -1.880% | -3,33…-0,43% | -2.55 | <1% | 32 | -1674 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 50 | 20 / 30 | +2.314% | -13,20…+17,83% | 0.29 | 61% | 11 | +1157 PLN |
| H4 kup i sprzedaj naraz · krypto | 228 | 75 / 153 | -2.118% | -3,35…-0,89% | -3.37 | <1% | 72 | -4830 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 12 | 0 / 12 | -18.966% | -33,32…-4,62% | -2.59 | <1% | 0 | -2276 PLN |
| H5 powrót do średniej · krypto | 71 | 23 / 48 | -2.868% | -4,60…-1,13% | -3.24 | <1% | 23 | -2036 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 20 | 6 / 14 | +8.731% | -33,88…+51,34% | 0.4 | 66% | 3 | +1746 PLN |
| panika | 125 | 33 / 92 | -4.017% | -5,65…-2,39% | -4.83 | <1% | 32 | -2087 USD, -2534 EUR, -401 PLN |
| trend spadkowy | 466 | 158 / 308 | -2.137% | -3,12…-1,15% | -4.24 | <1% | 147 | -9388 USD, -571 PLN |
| trend wzrostowy | 15 | 2 / 13 | -10.210% | -18,08…-2,34% | -2.54 | <1% | 2 | -377 USD, -1154 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.910% | -8,14…+2,32% | -1.09 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 55 | 15 / 40 | -2.190% | -5,17…+0,79% | -1.44 | 7% | 15 | -1288 USD, +83 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.703% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 26 | 6 / 20 | -6.581% | -10,90…-2,26% | -2.99 | <1% | 6 | -609 USD, -1102 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 25 | 5 / 20 | -2.093% | -4,26…+0,07% | -1.89 | 3% | 5 | -186 USD, -171 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 99 | 44 / 55 | -0.449% | -2,12…+1,22% | -0.53 | 30% | 41 | -1603 USD, +1158 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.545% | -15,81…+0,72% | -1.79 | 4% | 0 | -377 USD |
| H4 kup i sprzedaj naraz · boczny | 11 | 3 / 8 | +17.012% | -51,24…+85,26% | 0.49 | 69% | 0 | +1871 PLN |
| H4 kup i sprzedaj naraz · panika | 60 | 19 / 41 | -3.464% | -5,80…-1,12% | -2.9 | <1% | 18 | -945 USD, -897 EUR, -235 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 215 | 74 / 141 | -1.612% | -3,21…-0,01% | -1.98 | 2% | 66 | -4140 USD, +676 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 10 | 2 / 8 | -11.543% | -22,82…-0,26% | -2.01 | 2% | 2 | -1154 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 71 | 19 / 52 | -4.413% | -6,60…-2,23% | -3.96 | <1% | 19 | -1748 USD, -1385 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 48 | 0 / 48 | -5.767% | -7,55…-3,98% | -6.32 | <1% | 0 | -2031 USD, -572 EUR, -166 PLN |
| koszty | 74 | 0 / 74 | -1.810% | -2,37…-1,25% | -6.32 | <1% | 0 | -1015 USD, -270 EUR, -55 PLN |
| stop | 293 | 0 / 293 | -9.330% | -10,73…-7,93% | -13.06 | <1% | 0 | -16703 USD, -1700 EUR, -8934 PLN |
| sygnał | 12 | 0 / 12 | -6.756% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 24 | +0.344 pkt % | 0.86 | nie |
| H1 przecięcie średnich | kupno | 12 | +0.109 pkt % | 0.33 | nie |
| H1 przecięcie średnich | opcja | 24 | +3.927 pkt % | 0.88 | nie |
| H2 RSI odbicie | CFD | 13 | -0.288 pkt % | -2.25 | nie |
| H2 RSI odbicie | kupno | 7 | -0.507 pkt % | -2.55 | nie |
| H2 RSI odbicie | opcja | 13 | -6.997 pkt % | -1.74 | nie |
| H3 wybicie 20 świec | CFD | 37 | +0.131 pkt % | 0.65 | nie |
| H3 wybicie 20 świec | kupno | 18 | -0.212 pkt % | -1.03 | nie |
| H3 wybicie 20 świec | opcja | 37 | +0.024 pkt % | 0.01 | nie |
| H4 kup i sprzedaj naraz | CFD | 94 | +0.410 pkt % | 2.69 | tak |
| H4 kup i sprzedaj naraz | kupno | 54 | +0.147 pkt % | 0.81 | nie |
| H4 kup i sprzedaj naraz | opcja | 94 | +5.270 pkt % | 3.05 | tak |
| H5 powrót do średniej | CFD | 30 | +0.189 pkt % | 0.77 | nie |
| H5 powrót do średniej | kupno | 16 | -0.295 pkt % | -0.86 | nie |
| H5 powrót do średniej | opcja | 30 | +1.551 pkt % | 0.62 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
- D3 RSI(2) skrajny | opcja: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49864.1797 | 48231.8008 | -3.47% (-35 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48231.8008 | -3.66% (-37 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48231.8008 | +2.89% (+29 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1546.9 | -2.78% (-28 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1546.9 | -2.96% (-30 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1546.9 | +2.19% (+22 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.48 | -3.17% (-32 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.48 | -3.36% (-34 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.48 | +2.58% (+26 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7543 | -8.02% (-80 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7543 | -8.21% (-82 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7543 | +7.43% (+74 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 459.18 | -1.91% (-19 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 459.18 | -2.10% (-21 USD) |
| BNB-USD | CFD | spadek | 467.17 | 459.18 | +1.32% (+13 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0463 | -8.12% (-81 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0463 | -8.31% (-83 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0463 | +7.53% (+75 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.76 | -1.00% (-10 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.76 | -1.01% (-10 USD) |
| AAPL | CFD | spadek | 346.89 | 343.76 | +0.80% (+8 USD) |
| MSFT | kupno | wzrost | 465.9225 | 463.73 | -0.57% (-6 USD) |
| MSFT | CFD | wzrost | 465.9225 | 463.73 | -0.58% (-6 USD) |
| MSFT | CFD | spadek | 465.9225 | 463.73 | +0.36% (+4 USD) |
| NVDA | kupno | wzrost | 138.655 | 141.85 | +2.20% (+22 USD) |
| NVDA | CFD | wzrost | 138.655 | 141.85 | +2.20% (+22 USD) |
| NVDA | CFD | spadek | 138.655 | 141.85 | -2.41% (-24 USD) |
| AMZN | kupno | wzrost | 272.18 | 274.04 | +0.58% (+6 USD) |
| AMZN | CFD | wzrost | 272.18 | 274.04 | +0.58% (+6 USD) |
| AMZN | CFD | spadek | 272.18 | 274.04 | -0.79% (-8 USD) |
| TSLA | kupno | wzrost | 388.907 | 385.83 | -0.89% (-9 USD) |
| TSLA | CFD | wzrost | 388.907 | 385.83 | -0.90% (-9 USD) |
| TSLA | CFD | spadek | 388.907 | 385.83 | +0.68% (+7 USD) |
| META | kupno | wzrost | 726.67 | 729.11 | +0.24% (+2 USD) |
| META | CFD | wzrost | 726.67 | 729.11 | +0.23% (+2 USD) |
| META | CFD | spadek | 726.67 | 729.11 | -0.44% (-4 USD) |
| JPM | kupno | wzrost | 310.37 | 311.42 | +0.24% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.42 | +0.23% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.42 | -0.45% (-4 USD) |
| XOM | kupno | wzrost | 161.56 | 161.4 | -0.20% (-2 USD) |
| XOM | CFD | wzrost | 161.56 | 161.4 | -0.21% (-2 USD) |
| XOM | CFD | spadek | 161.56 | 161.4 | -0.01% (-0 USD) |
| SPY | kupno | wzrost | 736.57 | 738.58 | +0.17% (+2 USD) |
| SPY | CFD | wzrost | 736.57 | 738.58 | +0.21% (+2 USD) |
| SPY | CFD | spadek | 736.57 | 738.58 | -0.34% (-3 USD) |
| QQQ | kupno | wzrost | 676.042 | 678.67 | +0.29% (+3 USD) |
| QQQ | CFD | wzrost | 676.042 | 678.67 | +0.32% (+3 USD) |
| QQQ | CFD | spadek | 676.042 | 678.67 | -0.46% (-5 USD) |
| IWM | kupno | wzrost | 267.23 | 267.21 | -0.11% (-1 USD) |
| IWM | CFD | wzrost | 267.23 | 267.21 | -0.07% (-1 USD) |
| IWM | CFD | spadek | 267.23 | 267.21 | -0.06% (-1 USD) |
| GLD | kupno | wzrost | 328.95 | 329.02 | -0.08% (-1 USD) |
| GLD | CFD | wzrost | 328.95 | 329.02 | -0.05% (-0 USD) |
| GLD | CFD | spadek | 328.95 | 329.02 | -0.09% (-1 USD) |
| TLT | kupno | wzrost | 79.748 | 79.67 | -0.20% (-2 USD) |
| TLT | CFD | wzrost | 79.748 | 79.67 | -0.16% (-2 USD) |
| TLT | CFD | spadek | 79.748 | 79.67 | +0.03% (+0 USD) |
| EEM | kupno | wzrost | 56.26 | 56.77 | +0.81% (+8 USD) |
| EEM | CFD | wzrost | 56.26 | 56.77 | +0.84% (+8 USD) |
| EEM | CFD | spadek | 56.26 | 56.77 | -0.97% (-10 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.84 | +0.26% (+3 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.84 | +0.33% (+3 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.84 | -0.58% (-6 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.41 | +0.08% (+1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.41 | +0.15% (+1 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.41 | -0.40% (-4 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 750.08 | +0.00% (+0 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 750.08 | +0.07% (+1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 750.08 | -0.33% (-3 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 109.24 | +3.64% (+36 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 109.24 | +3.81% (+38 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 109.24 | -4.27% (-43 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.3 | +5.22% (+52 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.3 | +5.39% (+54 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.3 | -5.85% (-58 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.18 | +1.94% (+19 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.18 | +2.11% (+21 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.18 | -2.57% (-26 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 242.35 | +2.29% (+23 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 242.35 | +2.46% (+25 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 242.35 | -2.92% (-29 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 305.4 | -1.69% (-17 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 305.4 | -1.52% (-15 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 305.4 | +1.06% (+11 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.25 | -1.93% (-19 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.25 | -1.75% (-18 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.25 | +1.30% (+13 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32520.0 | -0.15% (-2 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32520.0 | +0.02% (+0 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32520.0 | -0.47% (-5 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.02 | +1.42% (+14 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.02 | +1.59% (+16 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.02 | -2.05% (-20 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.71 | +2.03% (+20 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.71 | +2.20% (+22 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.71 | -2.66% (-27 PLN) |
- Suma długich w USD: -331
- Suma długich w EUR: -4
- Suma długich w PLN: +87

To nie jest porada inwestycyjna.