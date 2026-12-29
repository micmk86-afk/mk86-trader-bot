# Laboratorium na papierze: stan na 2026-12-29 16:24 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 718, na zysk: 235, na stratę: 483; pozycji, które były na minusie i zamknęły się na plusie: 220.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 80 | 20 / 60 | -3.040% | -5,49…-0,59% | -2.43 | <1% | 20 | -2515 USD, +83 PLN |
| H2 RSI odbicie | 41 | 6 / 35 | -10.323% | -15,61…-5,03% | -3.82 | <1% | 6 | -1206 USD, -732 EUR, -2293 PLN |
| H3 wybicie 20 świec | 165 | 70 / 95 | +1.013% | -1,50…+3,53% | 0.79 | 79% | 67 | -2047 USD, -235 EUR, +3954 PLN |
| H4 kup i sprzedaj naraz | 333 | 114 / 219 | -1.824% | -4,40…+0,75% | -1.39 | 8% | 102 | -6214 USD, -897 EUR, +1036 PLN |
| H5 powrót do średniej | 97 | 25 / 72 | -6.055% | -8,71…-3,40% | -4.48 | <1% | 25 | -2292 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 287 | 108 / 179 | -0.237% | -0,37…-0,10% | -3.43 | <1% | 102 | -496 USD, -42 EUR, -142 PLN |
| kupno | 144 | 30 / 114 | -1.183% | -1,39…-0,98% | -11.44 | <1% | 26 | -1747 USD, -96 EUR, +140 PLN |
| opcja | 287 | 97 / 190 | -5.092% | -8,68…-1,50% | -2.78 | <1% | 92 | -12033 USD, -2460 EUR, -121 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 3 | 0 / 3 | -0.622% | -0,92…-0,33% | -4.1 | <1% | 0 | -19 USD |
| akcje USA | 4 | 2 / 2 | +0.297% | -0,60…+1,20% | 0.65 | 74% | 1 | +12 USD |
| krypto | 105 | 32 / 73 | -0.591% | -0,78…-0,40% | -6.06 | <1% | 10 | -620 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.771% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 15 | 0 / 15 | -10.907% | -17,96…-3,86% | -3.03 | <1% | 0 | -1636 USD |
| GPW | 133 | 59 / 74 | -0.093% | -7,07…+6,88% | -0.03 | 49% | 47 | -123 PLN |
| akcje USA | 26 | 5 / 21 | -7.544% | -14,92…-0,17% | -2.0 | 2% | 5 | -1962 USD |
| krypto | 499 | 166 / 333 | -2.140% | -2,91…-1,37% | -5.44 | <1% | 163 | -10678 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 143 | 56 / 87 | -0.088% | -0,29…+0,11% | -0.86 | 19% | 54 | +242 USD, -43 EUR, -325 PLN |
| CFD · wzrost | 144 | 52 / 92 | -0.385% | -0,56…-0,20% | -4.2 | <1% | 48 | -738 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 144 | 30 / 114 | -1.183% | -1,39…-0,98% | -11.44 | <1% | 26 | -1747 USD, -96 EUR, +140 PLN |
| opcja · spadek | 143 | 50 / 93 | -9.177% | -12,61…-5,74% | -5.24 | <1% | 49 | -1158 USD, -2154 EUR, -9811 PLN |
| opcja · wzrost | 144 | 47 / 97 | -1.034% | -7,27…+5,21% | -0.32 | 37% | 43 | -10875 USD, -305 EUR, +9691 PLN |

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
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +10.405% | +0,70…+20,11% | 2.1 | 98% | 27 | +3954 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 96 | 36 / 60 | -1.621% | -3,03…-0,21% | -2.25 | 1% | 36 | -1556 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 11 | 0 / 11 | -11.538% | -20,29…-2,78% | -2.58 | <1% | 0 | -1269 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.727% | -11,38…+14,83% | 0.26 | 60% | 17 | +1036 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 9 | 3 / 6 | -5.104% | -22,68…+12,47% | -0.57 | 28% | 3 | -459 USD |
| H4 kup i sprzedaj naraz · krypto | 238 | 82 / 156 | -1.885% | -3,08…-0,69% | -3.1 | <1% | 79 | -4486 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 2 | 0 / 2 | -18.477% | – | – | – | 0 | -370 USD |
| H5 powrót do średniej · krypto | 73 | 25 / 48 | -2.634% | -4,36…-0,91% | -3.0 | <1% | 25 | -1923 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 28 | 12 / 16 | +8.086% | -22,39…+38,56% | 0.52 | 70% | 9 | +2264 PLN |
| panika | 141 | 40 / 101 | -3.737% | -5,28…-2,20% | -4.76 | <1% | 39 | -2336 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 526 | 181 / 345 | -2.116% | -3,13…-1,10% | -4.09 | <1% | 170 | -10855 USD, -275 PLN |
| trend wzrostowy | 23 | 2 / 21 | -12.438% | -18,92…-5,96% | -3.76 | <1% | 2 | -1084 USD, -1776 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 63 | 15 / 48 | -2.605% | -5,31…+0,10% | -1.89 | 3% | 15 | -1724 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.708% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 30 | 6 / 24 | -7.927% | -12,38…-3,47% | -3.49 | <1% | 6 | -975 USD, -1403 PLN |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +27.691% | -8,80…+64,19% | 1.49 | 93% | 9 | +2492 PLN |
| H3 wybicie 20 świec · panika | 34 | 7 / 27 | -1.740% | -3,45…-0,03% | -1.99 | 2% | 7 | -191 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 115 | 54 / 61 | +0.338% | -1,44…+2,11% | 0.37 | 64% | 51 | -1480 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -8.825% | -16,37…-1,28% | -2.29 | 1% | 0 | -376 USD, -242 PLN |
| H4 kup i sprzedaj naraz · boczny | 11 | 3 / 8 | +17.085% | -51,15…+85,31% | 0.49 | 69% | 0 | +1879 PLN |
| H4 kup i sprzedaj naraz · panika | 67 | 24 / 43 | -3.370% | -5,70…-1,04% | -2.84 | <1% | 23 | -1191 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 241 | 85 / 156 | -1.580% | -3,23…+0,07% | -1.88 | 3% | 77 | -4669 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 14 | 2 / 12 | -13.491% | -22,95…-4,03% | -2.79 | <1% | 2 | -354 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 77 | 21 / 56 | -4.795% | -7,09…-2,50% | -4.1 | <1% | 21 | -2006 USD, -1686 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 56 | 0 / 56 | -5.495% | -7,10…-3,89% | -6.72 | <1% | 0 | -2144 USD, -643 EUR, -290 PLN |
| koszty | 81 | 0 / 81 | -1.837% | -2,37…-1,31% | -6.81 | <1% | 0 | -1100 USD, -334 EUR, -55 PLN |
| stop | 332 | 0 / 332 | -9.848% | -11,21…-8,49% | -14.2 | <1% | 0 | -20212 USD, -1700 EUR, -10784 PLN |
| sygnał | 14 | 0 / 14 | -5.706% | -9,16…-2,25% | -3.24 | <1% | 0 | -606 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 26 | 5 / 21 | -7.544% | -14,92…-0,17% | -2.0 | 2% | 5 | -1962 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 30 | +0.200 pkt % | 0.59 | nie |
| H1 przecięcie średnich | kupno | 15 | +0.178 pkt % | 0.72 | nie |
| H1 przecięcie średnich | opcja | 30 | +2.407 pkt % | 0.64 | nie |
| H2 RSI odbicie | CFD | 13 | -0.266 pkt % | -2.08 | nie |
| H2 RSI odbicie | kupno | 6 | -0.538 pkt % | -2.33 | nie |
| H2 RSI odbicie | opcja | 13 | -3.025 pkt % | -1.84 | nie |
| H3 wybicie 20 świec | CFD | 52 | +0.232 pkt % | 1.44 | nie |
| H3 wybicie 20 świec | kupno | 28 | -0.094 pkt % | -0.58 | nie |
| H3 wybicie 20 świec | opcja | 52 | +2.555 pkt % | 1.21 | nie |
| H4 kup i sprzedaj naraz | CFD | 107 | +0.375 pkt % | 2.81 | tak |
| H4 kup i sprzedaj naraz | kupno | 55 | +0.227 pkt % | 1.27 | nie |
| H4 kup i sprzedaj naraz | opcja | 107 | +5.251 pkt % | 3.4 | tak |
| H5 powrót do średniej | CFD | 35 | +0.084 pkt % | 0.35 | nie |
| H5 powrót do średniej | kupno | 14 | -0.410 pkt % | -1.05 | nie |
| H5 powrót do średniej | opcja | 35 | +0.996 pkt % | 0.39 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48227.6484 | -3.47% (-35 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48227.6484 | -3.66% (-37 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48227.6484 | +2.88% (+29 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1543.13 | -3.00% (-30 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1543.13 | -3.19% (-32 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1543.13 | +2.41% (+24 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.56 | -3.04% (-30 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.56 | -3.23% (-32 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.56 | +2.45% (+24 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7491 | -8.65% (-86 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7491 | -8.84% (-88 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7491 | +8.05% (+81 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 457.83 | -2.26% (-23 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 457.83 | -2.45% (-24 USD) |
| BNB-USD | CFD | spadek | 467.44 | 457.83 | +1.67% (+17 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0461 | -8.50% (-85 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0461 | -8.69% (-87 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0461 | +7.91% (+79 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.66 | -1.03% (-10 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.66 | -1.06% (-11 USD) |
| AAPL | CFD | spadek | 346.89 | 343.66 | +0.81% (+8 USD) |
| MSFT | kupno | wzrost | 465.9225 | 462.555 | -0.82% (-8 USD) |
| MSFT | CFD | wzrost | 465.9225 | 462.555 | -0.85% (-8 USD) |
| MSFT | CFD | spadek | 465.9225 | 462.555 | +0.60% (+6 USD) |
| NVDA | kupno | wzrost | 137.878 | 142.16 | +3.01% (+30 USD) |
| NVDA | CFD | wzrost | 137.878 | 142.16 | +2.98% (+30 USD) |
| NVDA | CFD | spadek | 137.878 | 142.16 | -3.23% (-32 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.13 | +0.25% (+2 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.13 | +0.22% (+2 USD) |
| AMZN | CFD | spadek | 272.18 | 273.13 | -0.47% (-5 USD) |
| TSLA | kupno | wzrost | 388.907 | 386.61 | -0.69% (-7 USD) |
| TSLA | CFD | wzrost | 388.907 | 386.61 | -0.72% (-7 USD) |
| TSLA | CFD | spadek | 388.907 | 386.61 | +0.47% (+5 USD) |
| META | kupno | wzrost | 726.67 | 727.705 | +0.04% (+0 USD) |
| META | CFD | wzrost | 726.67 | 727.705 | +0.02% (+0 USD) |
| META | CFD | spadek | 726.67 | 727.705 | -0.27% (-3 USD) |
| JPM | kupno | wzrost | 310.37 | 311.336 | +0.21% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.336 | +0.19% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.336 | -0.44% (-4 USD) |
| XOM | kupno | wzrost | 161.3 | 163.05 | +0.98% (+10 USD) |
| XOM | CFD | wzrost | 161.3 | 163.05 | +0.96% (+10 USD) |
| XOM | CFD | spadek | 161.3 | 163.05 | -1.21% (-12 USD) |
| SPY | kupno | wzrost | 736.55 | 737.365 | +0.01% (+0 USD) |
| SPY | CFD | wzrost | 736.55 | 737.365 | +0.03% (+0 USD) |
| SPY | CFD | spadek | 736.55 | 737.365 | -0.20% (-2 USD) |
| QQQ | kupno | wzrost | 676.042 | 678.49 | +0.26% (+3 USD) |
| QQQ | CFD | wzrost | 676.042 | 678.49 | +0.28% (+3 USD) |
| QQQ | CFD | spadek | 676.042 | 678.49 | -0.45% (-4 USD) |
| IWM | kupno | wzrost | 267.23 | 266.78 | -0.27% (-3 USD) |
| IWM | CFD | wzrost | 267.23 | 266.78 | -0.25% (-3 USD) |
| IWM | CFD | spadek | 267.23 | 266.78 | +0.08% (+1 USD) |
| GLD | kupno | wzrost | 328.95 | 326.48 | -0.85% (-9 USD) |
| GLD | CFD | wzrost | 328.95 | 326.48 | -0.84% (-8 USD) |
| GLD | CFD | spadek | 328.95 | 326.48 | +0.67% (+7 USD) |
| TLT | kupno | wzrost | 79.748 | 79.43 | -0.50% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.43 | -0.48% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.43 | +0.31% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.905 | +1.05% (+10 USD) |
| EEM | CFD | wzrost | 56.26 | 56.905 | +1.06% (+11 USD) |
| EEM | CFD | spadek | 56.26 | 56.905 | -1.23% (-12 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.9 | +0.29% (+3 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.9 | +0.36% (+4 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.9 | -0.62% (-6 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.47 | +0.12% (+1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.47 | +0.19% (+2 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.47 | -0.45% (-5 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 750.1 | +0.01% (+0 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 750.1 | +0.07% (+1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 750.1 | -0.34% (-3 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.84 | +3.26% (+33 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.84 | +3.42% (+34 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.84 | -3.89% (-39 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.82 | +5.64% (+56 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.82 | +5.80% (+58 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.82 | -6.27% (-63 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.14 | +1.88% (+19 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.14 | +2.05% (+20 PLN) |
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
| LPP.WA | kupno | wzrost | 32440.0 | 32640.0 | +0.22% (+2 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32640.0 | +0.38% (+4 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32640.0 | -0.85% (-8 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.03 | +1.45% (+14 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.03 | +1.62% (+16 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.03 | -2.08% (-21 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.05 | +2.43% (+24 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.05 | +2.59% (+26 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.05 | -3.06% (-31 PLN) |
- Suma długich w USD: -350
- Suma długich w EUR: -4
- Suma długich w PLN: +99

To nie jest porada inwestycyjna.