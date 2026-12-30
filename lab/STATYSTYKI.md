# Laboratorium na papierze: stan na 2026-12-30 05:29 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 840, na zysk: 257, na stratę: 583; pozycji, które były na minusie i zamknęły się na plusie: 242.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 85 | 22 / 63 | -2.825% | -5,20…-0,45% | -2.33 | <1% | 22 | -2485 USD, +83 PLN |
| H2 RSI odbicie | 48 | 7 / 41 | -9.600% | -14,20…-5,00% | -4.09 | <1% | 7 | -1575 USD, -732 EUR, -2301 PLN |
| H3 wybicie 20 świec | 186 | 72 / 114 | +1.481% | -1,42…+4,38% | 1.0 | 84% | 69 | -2507 USD, -235 EUR, +5496 PLN |
| H4 kup i sprzedaj naraz | 415 | 130 / 285 | -2.452% | -4,59…-0,31% | -2.25 | 1% | 118 | -9848 USD, -897 EUR, +568 PLN |
| H5 powrót do średniej | 106 | 26 / 80 | -5.892% | -8,35…-3,44% | -4.71 | <1% | 26 | -2658 USD, -732 EUR, -2855 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 335 | 123 / 212 | -0.247% | -0,37…-0,13% | -4.04 | <1% | 117 | -653 USD, -42 EUR, -134 PLN |
| kupno | 170 | 30 / 140 | -1.262% | -1,44…-1,08% | -13.92 | <1% | 26 | -2189 USD, -96 EUR, +140 PLN |
| opcja | 335 | 104 / 231 | -5.285% | -8,61…-1,96% | -3.12 | <1% | 99 | -16229 USD, -2460 EUR, +985 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.376% | -0,66…-0,09% | -2.59 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 118 | 32 / 86 | -0.652% | -0,82…-0,48% | -7.36 | <1% | 10 | -769 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.772% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 41 | 11 / 30 | -4.002% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 131 | 59 / 72 | +0.756% | -6,87…+8,38% | 0.19 | 58% | 47 | +991 PLN |
| akcje USA | 67 | 14 / 53 | -5.831% | -9,23…-2,43% | -3.36 | <1% | 14 | -3906 USD |
| krypto | 556 | 168 / 388 | -2.433% | -3,15…-1,71% | -6.61 | <1% | 165 | -13525 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 165 | 68 / 97 | -0.047% | -0,22…+0,13% | -0.52 | 30% | 66 | +283 USD, -43 EUR, -317 PLN |
| CFD · wzrost | 170 | 55 / 115 | -0.442% | -0,60…-0,28% | -5.49 | <1% | 51 | -936 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 170 | 30 / 140 | -1.262% | -1,44…-1,08% | -13.92 | <1% | 26 | -2189 USD, -96 EUR, +140 PLN |
| opcja · spadek | 165 | 57 / 108 | -8.104% | -11,30…-4,91% | -4.97 | <1% | 56 | -1072 USD, -2154 EUR, -10146 PLN |
| opcja · wzrost | 170 | 47 / 123 | -2.548% | -8,29…+3,20% | -0.87 | 19% | 43 | -15157 USD, -305 EUR, +11131 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 73 | 19 / 54 | -2.291% | -4,67…+0,09% | -1.89 | 3% | 19 | -1672 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.173% | -33,55…-4,80% | -2.61 | <1% | 0 | -2301 PLN |
| H2 RSI odbicie · akcje USA | 6 | 1 / 5 | -8.641% | -19,83…+2,55% | -1.51 | 7% | 1 | -518 USD |
| H2 RSI odbicie · krypto | 24 | 6 / 18 | -4.402% | -7,78…-1,03% | -2.56 | <1% | 6 | -1056 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +14.462% | +1,60…+27,33% | 2.2 | 99% | 27 | +5496 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.763% | -8,04…+0,51% | -1.72 | 4% | 2 | -527 USD |
| H3 wybicie 20 świec · krypto | 110 | 36 / 74 | -1.828% | -3,08…-0,57% | -2.85 | <1% | 36 | -2010 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.044% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +0.947% | -12,40…+14,29% | 0.14 | 56% | 17 | +568 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.288% | -10,13…-0,45% | -2.14 | 2% | 10 | -2115 USD |
| H4 kup i sprzedaj naraz · krypto | 270 | 82 / 188 | -2.415% | -3,52…-1,31% | -4.3 | <1% | 79 | -6519 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.846% | -29,06…-6,63% | -3.12 | <1% | 0 | -2855 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 79 | 25 / 54 | -2.869% | -4,53…-1,21% | -3.39 | <1% | 25 | -2266 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 29 | 13 / 16 | +11.285% | -20,72…+43,29% | 0.69 | 75% | 10 | -276 USD, +3548 PLN |
| panika | 159 | 41 / 118 | -3.869% | -5,27…-2,47% | -5.41 | <1% | 40 | -3219 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 611 | 195 / 416 | -2.345% | -3,27…-1,42% | -4.99 | <1% | 184 | -13766 USD, -564 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.461% | -12,74…-4,18% | -3.88 | <1% | 8 | -1811 USD, -1658 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 68 | 17 / 51 | -2.368% | -4,97…+0,23% | -1.78 | 4% | 17 | -1693 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.708% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 35 | 6 / 29 | -7.773% | -11,70…-3,85% | -3.88 | <1% | 6 | -1311 USD, -1410 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +43.494% | -5,53…+92,52% | 1.74 | 96% | 9 | +3914 PLN |
| H3 wybicie 20 świec · panika | 38 | 7 / 31 | -1.823% | -3,38…-0,27% | -2.3 | 1% | 7 | -292 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 132 | 56 / 76 | +0.034% | -1,57…+1,64% | 0.04 | 52% | 53 | -1839 USD, +1885 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 14 | 4 / 10 | +10.077% | -44,38…+64,53% | 0.36 | 64% | 1 | -276 USD, +1687 PLN |
| H4 kup i sprzedaj naraz · panika | 81 | 25 / 56 | -3.753% | -5,77…-1,73% | -3.64 | <1% | 24 | -1972 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 293 | 95 / 198 | -2.048% | -3,50…-0,59% | -2.76 | <1% | 87 | -6574 USD, +571 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.429% | -15,34…-3,52% | -3.13 | <1% | 6 | -1026 USD, -1520 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 83 | 21 / 62 | -4.870% | -7,04…-2,70% | -4.4 | <1% | 21 | -2349 USD, -1693 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 88 | 0 / 88 | -5.668% | -7,09…-4,25% | -7.83 | <1% | 0 | -3916 USD, -643 EUR, -428 PLN |
| koszty | 106 | 0 / 106 | -2.179% | -2,74…-1,62% | -7.67 | <1% | 0 | -1976 USD, -334 EUR |
| stop | 372 | 0 / 372 | -9.713% | -11,02…-8,41% | -14.6 | <1% | 0 | -23406 USD, -1700 EUR, -11027 PLN |
| sygnał | 17 | 0 / 17 | -5.699% | -8,84…-2,56% | -3.56 | <1% | 0 | -776 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 67 | 14 / 53 | -5.831% | -9,23…-2,43% | -3.36 | <1% | 14 | -3906 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 26 | +0.103 pkt % | 0.28 | nie |
| H1 przecięcie średnich | kupno | 13 | +0.185 pkt % | 0.64 | nie |
| H1 przecięcie średnich | opcja | 26 | +1.632 pkt % | 0.4 | nie |
| H2 RSI odbicie | CFD | 12 | -0.155 pkt % | -2.57 | nie |
| H2 RSI odbicie | kupno | 6 | -0.298 pkt % | -4.98 | nie |
| H2 RSI odbicie | opcja | 12 | -1.814 pkt % | -1.42 | nie |
| H3 wybicie 20 świec | CFD | 62 | +0.090 pkt % | 0.67 | nie |
| H3 wybicie 20 świec | kupno | 28 | -0.097 pkt % | -0.58 | nie |
| H3 wybicie 20 świec | opcja | 62 | +2.355 pkt % | 0.66 | nie |
| H4 kup i sprzedaj naraz | CFD | 123 | +0.241 pkt % | 2.08 | tak |
| H4 kup i sprzedaj naraz | kupno | 65 | +0.167 pkt % | 1.13 | nie |
| H4 kup i sprzedaj naraz | opcja | 123 | +3.261 pkt % | 2.45 | tak |
| H5 powrót do średniej | CFD | 36 | +0.092 pkt % | 0.39 | nie |
| H5 powrót do średniej | kupno | 17 | -0.076 pkt % | -0.23 | nie |
| H5 powrót do średniej | opcja | 36 | +1.325 pkt % | 0.53 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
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
| BTC-USD | kupno | wzrost | 49860.25 | 47877.3516 | -4.18% (-42 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 47877.3516 | -4.38% (-44 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 47877.3516 | +3.57% (+36 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1541.92 | -3.08% (-31 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1541.92 | -3.28% (-33 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1541.92 | +2.48% (+25 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.04 | -3.89% (-39 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.04 | -4.09% (-41 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.04 | +3.28% (+33 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7478 | -8.80% (-88 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7478 | -9.01% (-90 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7478 | +8.20% (+82 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 454.88 | -2.89% (-29 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 454.88 | -3.09% (-31 USD) |
| BNB-USD | CFD | spadek | 467.44 | 454.88 | +2.28% (+23 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.046 | -8.74% (-87 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.046 | -8.94% (-89 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.046 | +8.13% (+81 USD) |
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