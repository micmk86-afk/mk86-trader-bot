# Laboratorium na papierze: stan na 2026-12-29 13:27 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 661, na zysk: 217, na stratę: 444; pozycji, które były na minusie i zamknęły się na plusie: 202.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 76 | 20 / 56 | -2.513% | -4,92…-0,11% | -2.05 | 2% | 20 | -1993 USD, +83 PLN |
| H2 RSI odbicie | 37 | 6 / 31 | -9.635% | -15,21…-4,06% | -3.39 | <1% | 6 | -840 USD, -732 EUR, -1992 PLN |
| H3 wybicie 20 świec | 141 | 57 / 84 | +0.601% | -2,18…+3,39% | 0.42 | 66% | 54 | -2229 USD, -108 EUR, +3184 PLN |
| H4 kup i sprzedaj naraz | 312 | 109 / 203 | -1.448% | -4,12…+1,23% | -1.06 | 14% | 97 | -4941 USD, -897 EUR, +1322 PLN |
| H5 powrót do średniej | 93 | 25 / 68 | -5.593% | -8,23…-2,95% | -4.15 | <1% | 25 | -1922 USD, -732 EUR, -2546 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 263 | 101 / 162 | -0.222% | -0,36…-0,08% | -3.07 | <1% | 95 | -430 USD, -40 EUR, -113 PLN |
| kupno | 135 | 26 / 109 | -1.235% | -1,44…-1,03% | -11.61 | <1% | 22 | -1720 USD, -72 EUR, +124 PLN |
| opcja | 263 | 90 / 173 | -4.620% | -8,40…-0,84% | -2.39 | <1% | 85 | -9776 USD, -2358 EUR, -16 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 7 | 2 / 5 | -0.034% | -0,16…+0,09% | -0.54 | 29% | 0 | -2 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 105 | 32 / 73 | -0.591% | -0,78…-0,40% | -6.06 | <1% | 10 | -620 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 39 | 5 / 34 | -6.333% | -9,59…-3,08% | -3.81 | <1% | 5 | -2470 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 113 | 50 / 63 | -0.004% | -8,09…+8,08% | -0.0 | 50% | 38 | -5 PLN |
| akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| krypto | 491 | 160 / 331 | -2.232% | -3,01…-1,46% | -5.63 | <1% | 157 | -10957 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 128 | 53 / 75 | -0.004% | -0,21…+0,21% | -0.03 | 49% | 51 | +311 USD, -43 EUR, -273 PLN |
| CFD · wzrost | 135 | 48 / 87 | -0.428% | -0,61…-0,24% | -4.52 | <1% | 44 | -741 USD, +3 EUR, +160 PLN |
| kupno · wzrost | 135 | 26 / 109 | -1.235% | -1,44…-1,03% | -11.61 | <1% | 22 | -1720 USD, -72 EUR, +124 PLN |
| opcja · spadek | 128 | 47 / 81 | -7.755% | -11,37…-4,14% | -4.21 | <1% | 46 | +955 USD, -2154 EUR, -8726 PLN |
| opcja · wzrost | 135 | 43 / 92 | -1.647% | -8,15…+4,86% | -0.5 | 31% | 39 | -10730 USD, -203 EUR, +8710 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · krypto | 69 | 17 / 52 | -2.567% | -5,00…-0,13% | -2.07 | 2% | 17 | -1771 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 10 | 0 / 10 | -19.922% | -36,80…-3,05% | -2.31 | 1% | 0 | -1992 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -4.001% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 12 | 2 / 10 | -0.896% | -2,68…+0,89% | -0.99 | 16% | 2 | -108 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 24 | 21 / 3 | +13.265% | -1,11…+27,64% | 1.81 | 96% | 18 | +3184 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 92 | 32 / 60 | -1.889% | -3,33…-0,45% | -2.57 | <1% | 32 | -1738 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 58 | 26 / 32 | +2.279% | -11,24…+15,80% | 0.33 | 63% | 17 | +1322 PLN |
| H4 kup i sprzedaj naraz · krypto | 236 | 80 / 156 | -1.985% | -3,17…-0,80% | -3.27 | <1% | 77 | -4685 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 14 | 0 / 14 | -18.188% | -30,72…-5,65% | -2.84 | <1% | 0 | -2546 PLN |
| H5 powrót do średniej · krypto | 73 | 25 / 48 | -2.634% | -4,36…-0,91% | -2.99 | <1% | 25 | -1922 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 22 | 6 / 16 | +6.703% | -32,07…+45,48% | 0.34 | 63% | 3 | +1475 PLN |
| panika | 133 | 40 / 93 | -3.645% | -5,24…-2,05% | -4.49 | <1% | 39 | -2041 USD, -2470 EUR, -336 PLN |
| trend spadkowy | 489 | 169 / 320 | -1.864% | -2,85…-0,88% | -3.72 | <1% | 158 | -9508 USD, +392 PLN |
| trend wzrostowy | 17 | 2 / 15 | -11.240% | -18,89…-3,59% | -2.88 | <1% | 2 | -376 USD, -1535 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 61 | 15 / 46 | -2.415% | -5,14…+0,31% | -1.74 | 4% | 15 | -1556 USD, +83 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.708% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 26 | 6 / 20 | -6.579% | -10,90…-2,26% | -2.99 | <1% | 6 | -609 USD, -1102 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 28 | 7 / 21 | -1.658% | -3,71…+0,39% | -1.58 | 6% | 7 | -191 USD, -108 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 105 | 47 / 58 | -0.023% | -1,84…+1,79% | -0.02 | 49% | 44 | -1662 USD, +1639 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.513% | -15,73…+0,71% | -1.79 | 4% | 0 | -376 USD |
| H4 kup i sprzedaj naraz · boczny | 11 | 3 / 8 | +17.007% | -51,25…+85,26% | 0.49 | 69% | 0 | +1871 PLN |
| H4 kup i sprzedaj naraz · panika | 65 | 24 / 41 | -3.020% | -5,31…-0,73% | -2.59 | <1% | 23 | -896 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 224 | 80 / 144 | -1.290% | -2,87…+0,29% | -1.6 | 5% | 72 | -4045 USD, +1157 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 12 | 2 / 10 | -12.793% | -23,17…-2,42% | -2.42 | <1% | 2 | -1535 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.041% | -69,34…+11,26% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 73 | 21 / 52 | -4.138% | -6,30…-1,98% | -3.75 | <1% | 21 | -1636 USD, -1385 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 50 | 0 / 50 | -5.763% | -7,50…-4,03% | -6.5 | <1% | 0 | -2144 USD, -572 EUR, -166 PLN |
| koszty | 78 | 0 / 78 | -1.836% | -2,38…-1,29% | -6.62 | <1% | 0 | -1100 USD, -278 EUR, -55 PLN |
| stop | 304 | 0 / 304 | -9.334% | -10,71…-7,96% | -13.31 | <1% | 0 | -17028 USD, -1700 EUR, -9647 PLN |
| sygnał | 12 | 0 / 12 | -5.806% | -9,72…-1,89% | -2.9 | <1% | 0 | -504 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 26 | +0.356 pkt % | 0.97 | nie |
| H1 przecięcie średnich | kupno | 14 | +0.170 pkt % | 0.63 | nie |
| H1 przecięcie średnich | opcja | 26 | +4.116 pkt % | 1.0 | nie |
| H2 RSI odbicie | CFD | 12 | -0.310 pkt % | -2.27 | nie |
| H2 RSI odbicie | kupno | 7 | -0.504 pkt % | -2.54 | nie |
| H2 RSI odbicie | opcja | 12 | -7.573 pkt % | -1.76 | nie |
| H3 wybicie 20 świec | CFD | 42 | +0.168 pkt % | 0.88 | nie |
| H3 wybicie 20 świec | kupno | 21 | -0.223 pkt % | -1.22 | nie |
| H3 wybicie 20 świec | opcja | 42 | +0.361 pkt % | 0.16 | nie |
| H4 kup i sprzedaj naraz | CFD | 92 | +0.441 pkt % | 2.85 | tak |
| H4 kup i sprzedaj naraz | kupno | 52 | +0.186 pkt % | 1.01 | nie |
| H4 kup i sprzedaj naraz | opcja | 92 | +5.492 pkt % | 3.13 | tak |
| H5 powrót do średniej | CFD | 31 | +0.202 pkt % | 0.82 | nie |
| H5 powrót do średniej | kupno | 15 | -0.373 pkt % | -1.05 | nie |
| H5 powrót do średniej | opcja | 31 | +1.747 pkt % | 0.68 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48319.2109 | -3.29% (-33 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48319.2109 | -3.48% (-35 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48319.2109 | +2.70% (+27 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1548.3 | -2.68% (-27 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1548.3 | -2.87% (-29 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1548.3 | +2.09% (+21 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.54 | -3.07% (-31 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.54 | -3.26% (-33 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.54 | +2.48% (+25 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7532 | -8.14% (-81 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7532 | -8.33% (-83 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7532 | +7.56% (+76 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 459.3 | -1.94% (-19 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 459.3 | -2.13% (-21 USD) |
| BNB-USD | CFD | spadek | 467.44 | 459.3 | +1.35% (+14 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0464 | -7.88% (-79 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0464 | -8.07% (-81 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0464 | +7.29% (+73 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.76 | -1.00% (-10 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.76 | -1.01% (-10 USD) |
| AAPL | CFD | spadek | 346.89 | 343.76 | +0.80% (+8 USD) |
| MSFT | kupno | wzrost | 465.9225 | 463.73 | -0.57% (-6 USD) |
| MSFT | CFD | wzrost | 465.9225 | 463.73 | -0.58% (-6 USD) |
| MSFT | CFD | spadek | 465.9225 | 463.73 | +0.36% (+4 USD) |
| NVDA | kupno | wzrost | 137.878 | 141.85 | +2.78% (+28 USD) |
| NVDA | CFD | wzrost | 137.878 | 141.85 | +2.77% (+28 USD) |
| NVDA | CFD | spadek | 137.878 | 141.85 | -2.99% (-30 USD) |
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
| XOM | kupno | wzrost | 161.3 | 161.4 | -0.04% (-0 USD) |
| XOM | CFD | wzrost | 161.3 | 161.4 | -0.04% (-0 USD) |
| XOM | CFD | spadek | 161.3 | 161.4 | -0.17% (-2 USD) |
| SPY | kupno | wzrost | 736.55 | 738.58 | +0.18% (+2 USD) |
| SPY | CFD | wzrost | 736.55 | 738.58 | +0.21% (+2 USD) |
| SPY | CFD | spadek | 736.55 | 738.58 | -0.34% (-3 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 172.2 | +0.47% (+5 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.2 | +0.54% (+5 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.2 | -0.80% (-8 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.69 | +0.29% (+3 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.69 | +0.36% (+4 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.69 | -0.62% (-6 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 751.96 | +0.25% (+3 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 751.96 | +0.33% (+3 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 751.96 | -0.58% (-6 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 109.46 | +3.85% (+38 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 109.46 | +4.02% (+40 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 109.46 | -4.48% (-45 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.54 | +5.41% (+54 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.54 | +5.58% (+56 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.54 | -6.04% (-60 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.24 | +2.03% (+20 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.24 | +2.20% (+22 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.24 | -2.66% (-27 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 242.25 | +2.25% (+22 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 242.25 | +2.42% (+24 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 242.25 | -2.88% (-29 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 305.7 | -1.60% (-16 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 305.7 | -1.43% (-14 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 305.7 | +0.97% (+10 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.7 | -1.33% (-13 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.7 | -1.16% (-12 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.7 | +0.70% (+7 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32760.0 | +0.59% (+6 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32760.0 | +0.76% (+8 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32760.0 | -1.22% (-12 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.13 | +1.72% (+17 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.13 | +1.89% (+19 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.13 | -2.34% (-23 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.11 | +2.50% (+25 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.11 | +2.67% (+27 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.11 | -3.13% (-31 PLN) |
- Suma długich w USD: -319
- Suma długich w EUR: +2
- Suma długich w PLN: +113

To nie jest porada inwestycyjna.