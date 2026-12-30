# Laboratorium na papierze: stan na 2026-12-30 10:24 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 891, na zysk: 277, na stratę: 614; pozycji, które były na minusie i zamknęły się na plusie: 262.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 8 | 4 / 4 | +0.690% | -2,59…+3,97% | 0.41 | 66% | 4 | +127 USD, -72 PLN |
| H1 przecięcie średnich | 90 | 22 / 68 | -3.383% | -5,72…-1,05% | -2.84 | <1% | 22 | -3128 USD, +83 PLN |
| H2 RSI odbicie | 57 | 10 / 47 | -9.049% | -13,10…-4,99% | -4.37 | <1% | 10 | -1463 USD, -1401 EUR, -2293 PLN |
| H3 wybicie 20 świec | 190 | 73 / 117 | +1.152% | -1,70…+4,00% | 0.79 | 79% | 70 | -2749 USD, -235 EUR, +5173 PLN |
| H4 kup i sprzedaj naraz | 436 | 139 / 297 | -1.557% | -4,31…+1,19% | -1.11 | 13% | 127 | -10916 USD, -897 EUR, +5027 PLN |
| H5 powrót do średniej | 110 | 29 / 81 | -5.600% | -7,98…-3,22% | -4.6 | <1% | 29 | -2580 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 357 | 131 / 226 | -0.259% | -0,38…-0,14% | -4.35 | <1% | 125 | -742 USD, -55 EUR, -127 PLN |
| kupno | 177 | 36 / 141 | -1.182% | -1,36…-1,00% | -12.91 | <1% | 32 | -2140 USD, -96 EUR, +143 PLN |
| opcja | 357 | 110 / 247 | -4.451% | -8,32…-0,58% | -2.26 | 1% | 105 | -17827 USD, -3115 EUR, +5053 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.375% | -0,66…-0,09% | -2.58 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 122 | 38 / 84 | -0.557% | -0,74…-0,37% | -5.89 | <1% | 14 | -679 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 51 | 5 / 46 | -6.404% | -9,16…-3,65% | -4.55 | <1% | 5 | -3266 EUR |
| ETF USA | 41 | 11 / 30 | -4.001% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 142 | 65 / 77 | +3.570% | -5,43…+12,57% | 0.78 | 78% | 53 | +5069 PLN |
| akcje USA | 67 | 14 / 53 | -5.835% | -9,23…-2,44% | -3.37 | <1% | 14 | -3909 USD |
| krypto | 590 | 182 / 408 | -2.569% | -3,28…-1,86% | -7.12 | <1% | 179 | -15159 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 180 | 68 / 112 | -0.148% | -0,32…+0,02% | -1.72 | 4% | 66 | +110 USD, -57 EUR, -319 PLN |
| CFD · wzrost | 177 | 63 / 114 | -0.372% | -0,53…-0,21% | -4.54 | <1% | 59 | -852 USD, +2 EUR, +192 PLN |
| kupno · wzrost | 177 | 36 / 141 | -1.182% | -1,36…-1,00% | -12.91 | <1% | 32 | -2140 USD, -96 EUR, +143 PLN |
| opcja · spadek | 180 | 56 / 124 | -9.120% | -12,07…-6,17% | -6.06 | <1% | 55 | -3394 USD, -2809 EUR, -10212 PLN |
| opcja · wzrost | 177 | 54 / 123 | +0.298% | -6,85…+7,44% | 0.08 | 53% | 50 | -14433 USD, -305 EUR, +15266 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · krypto | 6 | 4 / 2 | +2.120% | -1,19…+5,42% | 1.26 | 90% | 4 | +127 USD |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 78 | 19 / 59 | -2.969% | -5,32…-0,61% | -2.47 | <1% | 19 | -2316 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 6 | 1 / 5 | -8.641% | -19,83…+2,55% | -1.51 | 7% | 1 | -518 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.499% | -6,70…-0,30% | -2.14 | 2% | 9 | -945 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 41 | 30 / 11 | +12.617% | +0,50…+24,73% | 2.04 | 98% | 27 | +5173 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.775% | -8,06…+0,51% | -1.72 | 4% | 2 | -528 USD |
| H3 wybicie 20 świec · krypto | 111 | 37 / 74 | -2.028% | -3,28…-0,78% | -3.18 | <1% | 37 | -2251 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.043% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 66 | 32 / 34 | +7.617% | -9,45…+24,68% | 0.87 | 81% | 23 | +5027 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.291% | -10,13…-0,45% | -2.14 | 2% | 10 | -2116 USD |
| H4 kup i sprzedaj naraz · krypto | 285 | 85 / 200 | -2.662% | -3,75…-1,57% | -4.8 | <1% | 82 | -7587 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 83 | 28 / 55 | -2.636% | -4,25…-1,03% | -3.21 | <1% | 28 | -2188 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 39 | 19 / 20 | +18.934% | -12,11…+49,98% | 1.2 | 88% | 16 | -276 USD, +7660 PLN |
| panika | 172 | 41 / 131 | -4.313% | -5,69…-2,93% | -6.13 | <1% | 40 | -3508 USD, -3266 EUR, -644 PLN |
| trend spadkowy | 639 | 209 / 430 | -2.408% | -3,30…-1,51% | -5.28 | <1% | 198 | -15112 USD, -275 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.501% | -12,80…-4,20% | -3.87 | <1% | 8 | -1813 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 6 | 4 / 2 | +2.120% | -1,19…+5,42% | 1.26 | 90% | 4 | +127 USD |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.170% | -7,85…+1,51% | -1.33 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 71 | 17 / 54 | -3.031% | -5,66…-0,41% | -2.26 | 1% | 17 | -2235 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.880% | -16,67…-5,09% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 38 | 9 / 29 | -6.847% | -10,61…-3,09% | -3.57 | <1% | 9 | -1199 USD, -1403 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +43.494% | -5,53…+92,52% | 1.74 | 96% | 9 | +3914 PLN |
| H3 wybicie 20 świec · panika | 41 | 7 / 34 | -2.426% | -4,33…-0,53% | -2.5 | <1% | 7 | -286 USD, -235 EUR, -473 PLN |
| H3 wybicie 20 świec · trend spadkowy | 133 | 57 / 76 | -0.162% | -1,76…+1,43% | -0.2 | 42% | 54 | -2085 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.359% | -13,68…-1,04% | -2.28 | 1% | 0 | -377 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 22 | 10 / 12 | +25.430% | -23,96…+74,81% | 1.01 | 84% | 7 | -276 USD, +5870 PLN |
| H4 kup i sprzedaj naraz · panika | 83 | 25 / 58 | -3.893% | -5,89…-1,90% | -3.83 | <1% | 24 | -2164 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 304 | 98 / 206 | -2.167% | -3,59…-0,75% | -2.99 | <1% | 90 | -7451 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 87 | 24 / 63 | -4.546% | -6,64…-2,45% | -4.25 | <1% | 24 | -2269 USD, -1686 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 88 | 0 / 88 | -5.662% | -7,08…-4,24% | -7.82 | <1% | 0 | -3911 USD, -643 EUR, -428 PLN |
| koszty | 112 | 0 / 112 | -2.238% | -2,79…-1,68% | -7.91 | <1% | 0 | -2101 USD, -334 EUR, -72 PLN |
| stop | 395 | 0 / 395 | -9.818% | -11,07…-8,57% | -15.36 | <1% | 0 | -25081 USD, -2369 EUR, -11332 PLN |
| sygnał | 19 | 0 / 19 | -6.480% | -9,56…-3,40% | -4.12 | <1% | 0 | -1038 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 67 | 14 / 53 | -5.835% | -9,23…-2,44% | -3.37 | <1% | 14 | -3909 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 33 | +0.196 pkt % | 0.54 | nie |
| H1 przecięcie średnich | kupno | 14 | -0.338 pkt % | -0.81 | nie |
| H1 przecięcie średnich | opcja | 33 | +1.997 pkt % | 0.5 | nie |
| H2 RSI odbicie | CFD | 18 | -0.181 pkt % | -0.75 | nie |
| H2 RSI odbicie | kupno | 9 | -0.354 pkt % | -0.73 | nie |
| H2 RSI odbicie | opcja | 18 | -2.269 pkt % | -0.82 | nie |
| H3 wybicie 20 świec | CFD | 64 | +0.105 pkt % | 0.8 | nie |
| H3 wybicie 20 świec | kupno | 27 | -0.158 pkt % | -1.01 | nie |
| H3 wybicie 20 świec | opcja | 64 | +2.028 pkt % | 0.61 | nie |
| H4 kup i sprzedaj naraz | CFD | 135 | +0.202 pkt % | 1.67 | nie |
| H4 kup i sprzedaj naraz | kupno | 68 | +0.038 pkt % | 0.24 | nie |
| H4 kup i sprzedaj naraz | opcja | 135 | +2.314 pkt % | 1.59 | nie |
| H5 powrót do średniej | CFD | 39 | +0.039 pkt % | 0.18 | nie |
| H5 powrót do średniej | kupno | 19 | -0.189 pkt % | -0.6 | nie |
| H5 powrót do średniej | opcja | 39 | +0.394 pkt % | 0.17 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49864.1797 | 48617.5391 | -2.70% (-27 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48617.5391 | -2.91% (-29 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48617.5391 | +2.09% (+21 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1572.24 | -1.18% (-12 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1572.24 | -1.39% (-14 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1572.24 | +0.57% (+6 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.18 | -2.03% (-20 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.18 | -2.24% (-22 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.18 | +1.42% (+14 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7549 | -7.95% (-79 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7549 | -8.16% (-82 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7549 | +7.34% (+73 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 459.61 | -1.82% (-18 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 459.61 | -2.03% (-20 USD) |
| BNB-USD | CFD | spadek | 467.17 | 459.61 | +1.21% (+12 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0466 | -7.44% (-74 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0466 | -7.65% (-77 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0466 | +6.83% (+68 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.4 | -1.11% (-11 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.4 | -1.14% (-11 USD) |
| AAPL | CFD | spadek | 346.89 | 343.4 | +0.87% (+9 USD) |
| MSFT | kupno | wzrost | 465.9225 | 461.84 | -0.98% (-10 USD) |
| MSFT | CFD | wzrost | 465.9225 | 461.84 | -1.01% (-10 USD) |
| MSFT | CFD | spadek | 465.9225 | 461.84 | +0.74% (+7 USD) |
| NVDA | kupno | wzrost | 138.655 | 140.11 | +0.95% (+9 USD) |
| NVDA | CFD | wzrost | 138.655 | 140.11 | +0.92% (+9 USD) |
| NVDA | CFD | spadek | 138.655 | 140.11 | -1.18% (-12 USD) |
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
| XOM | kupno | wzrost | 161.56 | 162.84 | +0.69% (+7 USD) |
| XOM | CFD | wzrost | 161.56 | 162.84 | +0.66% (+7 USD) |
| XOM | CFD | spadek | 161.56 | 162.84 | -0.92% (-9 USD) |
| SPY | kupno | wzrost | 736.57 | 736.27 | -0.14% (-1 USD) |
| SPY | CFD | wzrost | 736.57 | 736.27 | -0.13% (-1 USD) |
| SPY | CFD | spadek | 736.57 | 736.27 | -0.05% (-1 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 172.94 | +0.90% (+9 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.94 | +0.95% (+9 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.94 | -1.25% (-12 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.23 | +0.70% (+7 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.23 | +0.75% (+7 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.23 | -1.05% (-10 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 754.48 | +0.59% (+6 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 754.48 | +0.64% (+6 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 754.48 | -0.94% (-9 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.86 | +3.28% (+33 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.86 | +3.43% (+34 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.86 | -3.93% (-39 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.72 | +5.56% (+56 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.72 | +5.70% (+57 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.72 | -6.21% (-62 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.38 | +2.23% (+22 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.38 | +2.38% (+24 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.38 | -2.88% (-29 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.5 | +1.93% (+19 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.5 | +2.08% (+21 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.5 | -2.58% (-26 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 307.0 | -1.18% (-12 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 307.0 | -1.03% (-10 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 307.0 | +0.52% (+5 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.99 | -0.94% (-9 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.99 | -0.79% (-8 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.99 | +0.29% (+3 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32820.0 | +0.77% (+8 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32820.0 | +0.92% (+9 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32820.0 | -1.42% (-14 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.01 | +1.39% (+14 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.01 | +1.54% (+15 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.01 | -2.05% (-20 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.09 | +2.47% (+25 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.09 | +2.62% (+26 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.09 | -3.12% (-31 PLN) |
- Suma długich w USD: -350
- Suma długich w EUR: +13
- Suma długich w PLN: +110

To nie jest porada inwestycyjna.