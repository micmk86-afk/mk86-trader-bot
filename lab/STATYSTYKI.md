# Laboratorium na papierze: stan na 2026-12-29 18:15 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 729, na zysk: 235, na stratę: 494; pozycji, które były na minusie i zamknęły się na plusie: 220.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 80 | 20 / 60 | -3.040% | -5,49…-0,59% | -2.43 | <1% | 20 | -2515 USD, +83 PLN |
| H2 RSI odbicie | 41 | 6 / 35 | -10.323% | -15,61…-5,03% | -3.82 | <1% | 6 | -1206 USD, -732 EUR, -2293 PLN |
| H3 wybicie 20 świec | 167 | 70 / 97 | +1.043% | -1,43…+3,52% | 0.83 | 80% | 67 | -2081 USD, -235 EUR, +4058 PLN |
| H4 kup i sprzedaj naraz | 342 | 114 / 228 | -2.061% | -4,58…+0,46% | -1.6 | 5% | 102 | -7187 USD, -897 EUR, +1036 PLN |
| H5 powrót do średniej | 97 | 25 / 72 | -6.055% | -8,71…-3,40% | -4.48 | <1% | 25 | -2293 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 291 | 108 / 183 | -0.245% | -0,38…-0,11% | -3.58 | <1% | 102 | -534 USD, -42 EUR, -136 PLN |
| kupno | 147 | 30 / 117 | -1.204% | -1,40…-1,00% | -11.79 | <1% | 26 | -1814 USD, -96 EUR, +140 PLN |
| opcja | 291 | 97 / 194 | -5.298% | -8,85…-1,75% | -2.92 | <1% | 92 | -12935 USD, -2460 EUR, -22 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 3 | 0 / 3 | -0.622% | -0,92…-0,33% | -4.1 | <1% | 0 | -19 USD |
| akcje USA | 7 | 2 / 5 | -0.354% | -1,14…+0,43% | -0.88 | 19% | 1 | -25 USD |
| krypto | 105 | 32 / 73 | -0.591% | -0,78…-0,40% | -6.06 | <1% | 10 | -620 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.771% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 15 | 0 / 15 | -10.907% | -17,96…-3,86% | -3.03 | <1% | 0 | -1636 USD |
| GPW | 133 | 59 / 74 | -0.014% | -6,98…+6,96% | -0.0 | 50% | 47 | -19 PLN |
| akcje USA | 35 | 5 / 30 | -8.382% | -14,33…-2,43% | -2.76 | <1% | 5 | -2934 USD |
| krypto | 501 | 166 / 335 | -2.138% | -2,91…-1,37% | -5.46 | <1% | 163 | -10713 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 144 | 56 / 88 | -0.084% | -0,28…+0,12% | -0.83 | 20% | 54 | +242 USD, -43 EUR, -319 PLN |
| CFD · wzrost | 147 | 52 / 95 | -0.402% | -0,58…-0,23% | -4.46 | <1% | 48 | -776 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 147 | 30 / 117 | -1.204% | -1,40…-1,00% | -11.79 | <1% | 26 | -1814 USD, -96 EUR, +140 PLN |
| opcja · spadek | 144 | 50 / 94 | -9.070% | -12,47…-5,67% | -5.22 | <1% | 49 | -1194 USD, -2154 EUR, -9713 PLN |
| opcja · wzrost | 147 | 47 / 100 | -1.603% | -7,75…+4,54% | -0.51 | 31% | 43 | -11742 USD, -305 EUR, +9691 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -14.384% | – | – | – | 0 | -288 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 71 | 17 / 54 | -2.638% | -5,01…-0,27% | -2.18 | 1% | 17 | -1873 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 2 | 0 / 2 | -18.315% | – | – | – | 0 | -366 USD |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -4.001% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +10.679% | +1,06…+20,30% | 2.18 | 99% | 27 | +4058 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 98 | 36 / 62 | -1.623% | -3,00…-0,24% | -2.3 | 1% | 36 | -1590 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 11 | 0 / 11 | -11.538% | -20,29…-2,78% | -2.58 | <1% | 0 | -1269 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.727% | -11,38…+14,83% | 0.26 | 60% | 17 | +1036 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 18 | 3 / 15 | -7.953% | -17,73…+1,83% | -1.59 | 6% | 3 | -1431 USD |
| H4 kup i sprzedaj naraz · krypto | 238 | 82 / 156 | -1.885% | -3,08…-0,69% | -3.1 | <1% | 79 | -4487 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 2 | 0 / 2 | -18.477% | – | – | – | 0 | -370 USD |
| H5 powrót do średniej · krypto | 73 | 25 / 48 | -2.634% | -4,36…-0,91% | -3.0 | <1% | 25 | -1923 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 28 | 12 / 16 | +8.086% | -22,39…+38,56% | 0.52 | 70% | 9 | +2264 PLN |
| panika | 146 | 40 / 106 | -3.783% | -5,28…-2,28% | -4.95 | <1% | 39 | -2590 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 529 | 181 / 348 | -2.180% | -3,20…-1,16% | -4.21 | <1% | 170 | -11258 USD, -275 PLN |
| trend wzrostowy | 26 | 2 / 24 | -11.950% | -17,93…-5,97% | -3.91 | <1% | 2 | -1435 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 63 | 15 / 48 | -2.604% | -5,31…+0,10% | -1.89 | 3% | 15 | -1724 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.708% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 30 | 6 / 24 | -7.927% | -12,38…-3,47% | -3.49 | <1% | 6 | -975 USD, -1403 PLN |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +27.691% | -8,80…+64,19% | 1.49 | 93% | 9 | +2492 PLN |
| H3 wybicie 20 świec · panika | 36 | 7 / 29 | -1.738% | -3,36…-0,12% | -2.1 | 2% | 7 | -225 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 115 | 54 / 61 | +0.338% | -1,44…+2,11% | 0.37 | 64% | 51 | -1481 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 11 | 3 / 8 | +17.085% | -51,15…+85,31% | 0.49 | 69% | 0 | +1879 PLN |
| H4 kup i sprzedaj naraz · panika | 70 | 24 / 46 | -3.540% | -5,80…-1,28% | -3.06 | <1% | 23 | -1411 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 244 | 85 / 159 | -1.726% | -3,38…-0,07% | -2.05 | 2% | 77 | -5072 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 17 | 2 / 15 | -13.172% | -21,47…-4,87% | -3.11 | <1% | 2 | -705 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 77 | 21 / 56 | -4.795% | -7,09…-2,50% | -4.1 | <1% | 21 | -2006 USD, -1686 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 58 | 0 / 58 | -5.544% | -7,12…-3,97% | -6.89 | <1% | 0 | -2144 USD, -643 EUR, -428 PLN |
| koszty | 83 | 0 / 83 | -1.834% | -2,35…-1,31% | -6.93 | <1% | 0 | -1134 USD, -334 EUR, -55 PLN |
| stop | 339 | 0 / 339 | -9.860% | -11,21…-8,51% | -14.33 | <1% | 0 | -21184 USD, -1700 EUR, -10542 PLN |
| sygnał | 14 | 0 / 14 | -5.705% | -9,16…-2,25% | -3.24 | <1% | 0 | -606 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 35 | 5 / 30 | -8.382% | -14,33…-2,43% | -2.76 | <1% | 5 | -2934 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 29 | +0.082 pkt % | 0.25 | nie |
| H1 przecięcie średnich | kupno | 15 | +0.178 pkt % | 0.72 | nie |
| H1 przecięcie średnich | opcja | 29 | +1.208 pkt % | 0.33 | nie |
| H2 RSI odbicie | CFD | 11 | -0.242 pkt % | -1.64 | nie |
| H2 RSI odbicie | kupno | 5 | -0.521 pkt % | -1.84 | nie |
| H2 RSI odbicie | opcja | 11 | -2.467 pkt % | -1.3 | nie |
| H3 wybicie 20 świec | CFD | 54 | +0.174 pkt % | 1.13 | nie |
| H3 wybicie 20 świec | kupno | 26 | -0.163 pkt % | -1.04 | nie |
| H3 wybicie 20 świec | opcja | 54 | +1.961 pkt % | 0.87 | nie |
| H4 kup i sprzedaj naraz | CFD | 104 | +0.316 pkt % | 2.31 | tak |
| H4 kup i sprzedaj naraz | kupno | 52 | +0.243 pkt % | 1.29 | nie |
| H4 kup i sprzedaj naraz | opcja | 104 | +4.507 pkt % | 2.77 | tak |
| H5 powrót do średniej | CFD | 33 | +0.125 pkt % | 0.48 | nie |
| H5 powrót do średniej | kupno | 14 | -0.352 pkt % | -0.86 | nie |
| H5 powrót do średniej | opcja | 33 | +1.838 pkt % | 0.67 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48002.0312 | -3.93% (-39 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48002.0312 | -4.12% (-41 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48002.0312 | +3.33% (+33 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1532.02 | -3.70% (-37 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1532.02 | -3.90% (-39 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1532.02 | +3.11% (+31 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.02 | -3.92% (-39 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.02 | -4.11% (-41 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.02 | +3.33% (+33 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7459 | -9.04% (-90 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7459 | -9.23% (-92 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7459 | +8.44% (+84 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 457.26 | -2.38% (-24 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 457.26 | -2.57% (-26 USD) |
| BNB-USD | CFD | spadek | 467.44 | 457.26 | +1.79% (+18 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0459 | -8.84% (-88 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0459 | -9.03% (-90 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0459 | +8.24% (+82 USD) |
| AAPL | kupno | wzrost | 346.89 | 342.33 | -1.41% (-14 USD) |
| AAPL | CFD | wzrost | 346.89 | 342.33 | -1.44% (-14 USD) |
| AAPL | CFD | spadek | 346.89 | 342.33 | +1.19% (+12 USD) |
| MSFT | kupno | wzrost | 465.9225 | 460.15 | -1.34% (-13 USD) |
| MSFT | CFD | wzrost | 465.9225 | 460.15 | -1.37% (-14 USD) |
| MSFT | CFD | spadek | 465.9225 | 460.15 | +1.11% (+11 USD) |
| NVDA | kupno | wzrost | 137.878 | 140.155 | +1.55% (+16 USD) |
| NVDA | CFD | wzrost | 137.878 | 140.155 | +1.52% (+15 USD) |
| NVDA | CFD | spadek | 137.878 | 140.155 | -1.78% (-18 USD) |
| AMZN | kupno | wzrost | 272.18 | 272.92 | +0.17% (+2 USD) |
| AMZN | CFD | wzrost | 272.18 | 272.92 | +0.14% (+1 USD) |
| AMZN | CFD | spadek | 272.18 | 272.92 | -0.40% (-4 USD) |
| TSLA | kupno | wzrost | 388.907 | 385.425 | -1.00% (-10 USD) |
| TSLA | CFD | wzrost | 388.907 | 385.425 | -1.02% (-10 USD) |
| TSLA | CFD | spadek | 388.907 | 385.425 | +0.77% (+8 USD) |
| META | kupno | wzrost | 726.67 | 723.85 | -0.49% (-5 USD) |
| META | CFD | wzrost | 726.67 | 723.85 | -0.52% (-5 USD) |
| META | CFD | spadek | 726.67 | 723.85 | +0.26% (+3 USD) |
| JPM | kupno | wzrost | 310.37 | 311.23 | +0.18% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.23 | +0.15% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.23 | -0.40% (-4 USD) |
| XOM | kupno | wzrost | 161.3 | 162.96 | +0.93% (+9 USD) |
| XOM | CFD | wzrost | 161.3 | 162.96 | +0.90% (+9 USD) |
| XOM | CFD | spadek | 161.3 | 162.96 | -1.16% (-12 USD) |
| SPY | kupno | wzrost | 736.55 | 735.72 | -0.21% (-2 USD) |
| SPY | CFD | wzrost | 736.55 | 735.72 | -0.20% (-2 USD) |
| SPY | CFD | spadek | 736.55 | 735.72 | +0.03% (+0 USD) |
| QQQ | kupno | wzrost | 676.042 | 675.8799 | -0.12% (-1 USD) |
| QQQ | CFD | wzrost | 676.042 | 675.8799 | -0.11% (-1 USD) |
| QQQ | CFD | spadek | 676.042 | 675.8799 | -0.06% (-1 USD) |
| IWM | kupno | wzrost | 267.23 | 266.64 | -0.32% (-3 USD) |
| IWM | CFD | wzrost | 267.23 | 266.64 | -0.31% (-3 USD) |
| IWM | CFD | spadek | 267.23 | 266.64 | +0.13% (+1 USD) |
| GLD | kupno | wzrost | 328.95 | 325.53 | -1.14% (-11 USD) |
| GLD | CFD | wzrost | 328.95 | 325.53 | -1.13% (-11 USD) |
| GLD | CFD | spadek | 328.95 | 325.53 | +0.95% (+10 USD) |
| TLT | kupno | wzrost | 79.748 | 79.4559 | -0.47% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.4559 | -0.45% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.4559 | +0.28% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.8 | +0.86% (+9 USD) |
| EEM | CFD | wzrost | 56.26 | 56.8 | +0.87% (+9 USD) |
| EEM | CFD | spadek | 56.26 | 56.8 | -1.05% (-10 USD) |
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
- Suma długich w USD: -424
- Suma długich w EUR: +1
- Suma długich w PLN: +100

To nie jest porada inwestycyjna.