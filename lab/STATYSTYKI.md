# Laboratorium na papierze: stan na 2026-12-30 12:54 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 927, na zysk: 286, na stratę: 641; pozycji, które były na minusie i zamknęły się na plusie: 271.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 10 | 5 / 5 | +0.678% | -2,17…+3,52% | 0.47 | 68% | 5 | +153 USD, -85 PLN |
| H1 przecięcie średnich | 90 | 22 / 68 | -3.383% | -5,72…-1,05% | -2.84 | <1% | 22 | -3128 USD, +83 PLN |
| H2 RSI odbicie | 61 | 13 / 48 | -7.871% | -11,96…-3,78% | -3.77 | <1% | 13 | -1463 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 208 | 74 / 134 | +0.509% | -2,15…+3,17% | 0.37 | 64% | 71 | -2882 USD, -235 EUR, +4175 PLN |
| H4 kup i sprzedaj naraz | 444 | 140 / 304 | -1.666% | -4,37…+1,04% | -1.21 | 11% | 128 | -10916 USD, -897 EUR, +4419 PLN |
| H5 powrót do średniej | 114 | 32 / 82 | -5.282% | -7,62…-2,95% | -4.44 | <1% | 32 | -2580 USD, -732 EUR, -2710 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 371 | 138 / 233 | -0.255% | -0,37…-0,14% | -4.4 | <1% | 132 | -742 USD, -55 EUR, -148 PLN |
| kupno | 185 | 36 / 149 | -1.179% | -1,35…-1,01% | -13.43 | <1% | 32 | -2167 USD, -96 EUR, +80 PLN |
| opcja | 371 | 112 / 259 | -4.585% | -8,33…-0,84% | -2.4 | <1% | 107 | -17908 USD, -3115 EUR, +4013 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.375% | -0,66…-0,09% | -2.58 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 125 | 40 / 85 | -0.541% | -0,72…-0,36% | -5.81 | <1% | 14 | -676 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 51 | 5 / 46 | -6.404% | -9,16…-3,65% | -4.55 | <1% | 5 | -3266 EUR |
| ETF USA | 41 | 11 / 30 | -4.001% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 169 | 73 / 96 | +2.334% | -5,28…+9,95% | 0.6 | 73% | 61 | +3945 PLN |
| akcje USA | 67 | 14 / 53 | -5.835% | -9,23…-2,44% | -3.37 | <1% | 14 | -3909 USD |
| krypto | 599 | 183 / 416 | -2.549% | -3,25…-1,85% | -7.16 | <1% | 180 | -15266 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 186 | 74 / 112 | -0.126% | -0,29…+0,04% | -1.5 | 7% | 72 | +110 USD, -57 EUR, -286 PLN |
| CFD · wzrost | 185 | 64 / 121 | -0.385% | -0,54…-0,23% | -4.86 | <1% | 60 | -852 USD, +2 EUR, +138 PLN |
| kupno · wzrost | 185 | 36 / 149 | -1.179% | -1,35…-1,01% | -13.43 | <1% | 32 | -2167 USD, -96 EUR, +80 PLN |
| opcja · spadek | 186 | 58 / 128 | -8.598% | -11,51…-5,69% | -5.79 | <1% | 57 | -3394 USD, -2809 EUR, -9790 PLN |
| opcja · wzrost | 185 | 54 / 131 | -0.550% | -7,42…+6,32% | -0.16 | 44% | 50 | -14514 USD, -305 EUR, +13802 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 1 / 3 | -2.127% | -5,36…+1,10% | -1.29 | 10% | 1 | -85 PLN |
| D3 RSI(2) skrajny · krypto | 6 | 4 / 2 | +2.547% | -1,11…+6,21% | 1.37 | 91% | 4 | +153 USD |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 78 | 19 / 59 | -2.969% | -5,32…-0,61% | -2.47 | <1% | 19 | -2316 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 6 | 1 / 5 | -8.641% | -19,83…+2,55% | -1.51 | 7% | 1 | -518 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.499% | -6,70…-0,30% | -2.14 | 2% | 9 | -945 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 50 | 30 / 20 | +8.350% | -2,03…+18,73% | 1.58 | 94% | 27 | +4175 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.775% | -8,06…+0,51% | -1.72 | 4% | 2 | -528 USD |
| H3 wybicie 20 świec · krypto | 120 | 38 / 82 | -1.987% | -3,15…-0,83% | -3.36 | <1% | 38 | -2384 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.043% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.971% | -9,30…+21,24% | 0.77 | 78% | 24 | +4419 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.291% | -10,13…-0,45% | -2.14 | 2% | 10 | -2116 USD |
| H4 kup i sprzedaj naraz · krypto | 285 | 85 / 200 | -2.662% | -3,75…-1,57% | -4.8 | <1% | 82 | -7587 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 20 | 3 / 17 | -13.548% | -23,34…-3,75% | -2.71 | <1% | 3 | -2710 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 83 | 28 / 55 | -2.636% | -4,25…-1,03% | -3.21 | <1% | 28 | -2188 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 58 | 23 / 35 | +10.953% | -10,20…+32,10% | 1.02 | 85% | 20 | -276 USD, +6629 PLN |
| panika | 175 | 41 / 134 | -4.281% | -5,64…-2,92% | -6.18 | <1% | 40 | -3581 USD, -3266 EUR, -644 PLN |
| trend spadkowy | 653 | 214 / 439 | -2.376% | -3,25…-1,50% | -5.32 | <1% | 203 | -15146 USD, -367 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.501% | -12,80…-4,20% | -3.87 | <1% | 8 | -1813 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 8 | 5 / 3 | +1.747% | -1,14…+4,63% | 1.19 | 88% | 5 | +153 USD, -13 PLN |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.170% | -7,85…+1,51% | -1.33 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 71 | 17 / 54 | -3.031% | -5,66…-0,41% | -2.26 | 1% | 17 | -2235 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.880% | -16,67…-5,09% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 40 | 10 / 30 | -6.571% | -10,16…-2,98% | -3.59 | <1% | 10 | -1199 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 18 | 9 / 9 | +16.204% | -11,31…+43,72% | 1.15 | 87% | 9 | +2917 PLN |
| H3 wybicie 20 świec · panika | 44 | 7 / 37 | -2.428% | -4,21…-0,65% | -2.68 | <1% | 7 | -360 USD, -235 EUR, -473 PLN |
| H3 wybicie 20 świec · trend spadkowy | 139 | 58 / 81 | -0.198% | -1,73…+1,33% | -0.25 | 40% | 55 | -2145 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.359% | -13,68…-1,04% | -2.28 | 1% | 0 | -377 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 28 | 10 / 18 | +17.902% | -21,14…+56,95% | 0.9 | 82% | 7 | -276 USD, +5288 PLN |
| H4 kup i sprzedaj naraz · panika | 83 | 25 / 58 | -3.893% | -5,89…-1,90% | -3.83 | <1% | 24 | -2164 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 306 | 99 / 207 | -2.162% | -3,57…-0,75% | -3.0 | <1% | 91 | -7451 USD, +835 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 89 | 25 / 64 | -4.474% | -6,53…-2,42% | -4.27 | <1% | 25 | -2269 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 91 | 0 / 91 | -5.556% | -6,94…-4,18% | -7.89 | <1% | 0 | -3985 USD, -643 EUR, -428 PLN |
| koszty | 121 | 0 / 121 | -2.203% | -2,72…-1,69% | -8.36 | <1% | 0 | -2154 USD, -334 EUR, -177 PLN |
| stop | 410 | 0 / 410 | -9.844% | -11,08…-8,61% | -15.66 | <1% | 0 | -25080 USD, -2369 EUR, -12911 PLN |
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
| H1 przecięcie średnich | CFD | 34 | +0.205 pkt % | 0.58 | nie |
| H1 przecięcie średnich | kupno | 14 | -0.338 pkt % | -0.81 | nie |
| H1 przecięcie średnich | opcja | 34 | +2.075 pkt % | 0.54 | nie |
| H2 RSI odbicie | CFD | 19 | +0.036 pkt % | 0.13 | nie |
| H2 RSI odbicie | kupno | 9 | -0.354 pkt % | -0.73 | nie |
| H2 RSI odbicie | opcja | 19 | +2.631 pkt % | 0.56 | nie |
| H3 wybicie 20 świec | CFD | 68 | +0.046 pkt % | 0.33 | nie |
| H3 wybicie 20 świec | kupno | 31 | -0.254 pkt % | -1.35 | nie |
| H3 wybicie 20 świec | opcja | 68 | +2.691 pkt % | 0.61 | nie |
| H4 kup i sprzedaj naraz | CFD | 127 | +0.214 pkt % | 1.63 | nie |
| H4 kup i sprzedaj naraz | kupno | 65 | +0.016 pkt % | 0.09 | nie |
| H4 kup i sprzedaj naraz | opcja | 127 | +2.421 pkt % | 1.37 | nie |
| H5 powrót do średniej | CFD | 39 | +0.128 pkt % | 0.58 | nie |
| H5 powrót do średniej | kupno | 19 | -0.108 pkt % | -0.37 | nie |
| H5 powrót do średniej | opcja | 39 | +1.939 pkt % | 0.75 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 48626.1484 | -2.68% (-27 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48626.1484 | -2.89% (-29 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48626.1484 | +2.07% (+21 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1577.96 | -0.82% (-8 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1577.96 | -1.03% (-10 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1577.96 | +0.21% (+2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.31 | -1.82% (-18 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.31 | -2.03% (-20 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.31 | +1.20% (+12 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7555 | -7.87% (-79 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7555 | -8.09% (-81 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7555 | +7.26% (+73 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 460.62 | -1.60% (-16 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 460.62 | -1.81% (-18 USD) |
| BNB-USD | CFD | spadek | 467.17 | 460.62 | +0.99% (+10 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0468 | -7.11% (-71 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0468 | -7.32% (-73 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0468 | +6.49% (+65 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 172.98 | +0.92% (+9 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.98 | +0.97% (+10 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.98 | -1.28% (-13 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.245 | +0.71% (+7 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.245 | +0.76% (+8 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.245 | -1.06% (-11 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 755.0 | +0.66% (+7 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 755.0 | +0.71% (+7 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 755.0 | -1.01% (-10 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.48 | +2.91% (+29 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.48 | +3.06% (+31 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.48 | -3.57% (-36 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.54 | +5.41% (+54 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.54 | +5.56% (+56 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.54 | -6.07% (-61 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.04 | +1.73% (+17 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.04 | +1.88% (+19 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.04 | -2.38% (-24 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 240.55 | +1.53% (+15 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 240.55 | +1.67% (+17 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 240.55 | -2.18% (-22 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 305.1 | -1.79% (-18 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 305.1 | -1.64% (-16 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 305.1 | +1.14% (+11 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.86 | -1.12% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.86 | -0.97% (-10 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.86 | +0.46% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32940.0 | +1.14% (+11 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32940.0 | +1.29% (+13 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32940.0 | -1.79% (-18 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.5 | +0.03% (+0 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.5 | +0.18% (+2 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.5 | -0.68% (-7 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.78 | +2.11% (+21 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.78 | +2.26% (+23 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.78 | -2.76% (-28 PLN) |
- Suma długich w USD: -338
- Suma długich w EUR: +14
- Suma długich w PLN: +74

To nie jest porada inwestycyjna.