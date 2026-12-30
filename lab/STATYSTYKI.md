# Laboratorium na papierze: stan na 2026-12-30 16:31 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 1011, na zysk: 303, na stratę: 708; pozycji, które były na minusie i zamknęły się na plusie: 284.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 9 | 6 / 3 | +1.578% | -1,83…+4,99% | 0.91 | 82% | 6 | +231 USD, -89 PLN |
| H1 przecięcie średnich | 106 | 28 / 78 | -2.723% | -5,12…-0,33% | -2.23 | 1% | 28 | -2969 USD, +83 PLN |
| H2 RSI odbicie | 67 | 14 / 53 | -8.061% | -11,93…-4,20% | -4.09 | <1% | 14 | -2063 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 228 | 80 / 148 | +0.450% | -2,00…+2,90% | 0.36 | 64% | 73 | -2845 USD, -48 EUR, +3918 PLN |
| H4 kup i sprzedaj naraz | 477 | 141 / 336 | -2.060% | -4,59…+0,47% | -1.59 | 6% | 129 | -13346 USD, -897 EUR, +4419 PLN |
| H5 powrót do średniej | 124 | 34 / 90 | -5.550% | -7,80…-3,30% | -4.83 | <1% | 34 | -3440 USD, -732 EUR, -2710 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 403 | 147 / 256 | -0.263% | -0,37…-0,16% | -4.81 | <1% | 139 | -857 USD, -48 EUR, -157 PLN |
| kupno | 205 | 36 / 169 | -1.213% | -1,37…-1,06% | -15.2 | <1% | 32 | -2447 USD, -110 EUR, +70 PLN |
| opcja | 403 | 120 / 283 | -5.032% | -8,52…-1,54% | -2.83 | <1% | 113 | -21130 USD, -2921 EUR, +3772 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 11 | 4 / 7 | +0.001% | -0,12…+0,12% | 0.01 | 50% | 0 | +0 EUR |
| ETF USA | 15 | 1 / 14 | -0.453% | -0,59…-0,32% | -6.45 | <1% | 0 | -68 USD |
| akcje USA | 17 | 4 / 13 | -0.236% | -0,56…+0,09% | -1.41 | 8% | 1 | -40 USD |
| krypto | 130 | 40 / 90 | -0.553% | -0,73…-0,38% | -6.18 | <1% | 14 | -719 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 57 | 9 / 48 | -5.401% | -8,01…-2,79% | -4.06 | <1% | 5 | -3079 EUR |
| ETF USA | 73 | 15 / 58 | -4.692% | -7,94…-1,45% | -2.83 | <1% | 15 | -3425 USD |
| GPW | 172 | 73 / 99 | +2.142% | -5,35…+9,63% | 0.56 | 71% | 61 | +3685 PLN |
| akcje USA | 85 | 21 / 64 | -4.973% | -8,07…-1,88% | -3.15 | <1% | 21 | -4227 USD |
| krypto | 624 | 185 / 439 | -2.689% | -3,37…-2,01% | -7.72 | <1% | 182 | -16781 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 198 | 81 / 117 | -0.119% | -0,28…+0,04% | -1.45 | 7% | 79 | +108 USD, -57 EUR, -287 PLN |
| CFD · wzrost | 205 | 66 / 139 | -0.403% | -0,54…-0,26% | -5.61 | <1% | 60 | -965 USD, +9 EUR, +130 PLN |
| kupno · wzrost | 205 | 36 / 169 | -1.213% | -1,37…-1,06% | -15.2 | <1% | 32 | -2447 USD, -110 EUR, +70 PLN |
| opcja · spadek | 198 | 64 / 134 | -7.917% | -10,79…-5,04% | -5.4 | <1% | 63 | -3074 USD, -2809 EUR, -9793 PLN |
| opcja · wzrost | 205 | 56 / 149 | -2.245% | -8,51…+4,02% | -0.7 | 24% | 50 | -18056 USD, -112 EUR, +13565 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 1 / 3 | -2.221% | -5,43…+0,99% | -1.36 | 9% | 1 | -89 PLN |
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +4.458% | – | – | – | 2 | +89 USD |
| D3 RSI(2) skrajny · krypto | 3 | 3 / 0 | +4.723% | -1,13…+10,57% | 1.58 | 94% | 3 | +142 USD |
| H1 przecięcie średnich · ETF USA | 13 | 4 / 9 | -1.174% | -11,51…+9,16% | -0.22 | 41% | 4 | -153 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 4 | 2 / 2 | -1.011% | -26,41…+24,39% | -0.08 | 47% | 2 | -40 USD |
| H1 przecięcie średnich · krypto | 84 | 19 / 65 | -3.305% | -5,55…-1,06% | -2.88 | <1% | 19 | -2776 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · ETF USA | 6 | 0 / 6 | -10.910% | -23,35…+1,53% | -1.72 | 4% | 0 | -655 USD |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 6 | 2 / 4 | -7.729% | -18,88…+3,42% | -1.36 | 9% | 2 | -464 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.499% | -6,70…-0,30% | -2.14 | 2% | 9 | -945 USD |
| H3 wybicie 20 świec · ETF Europa | 24 | 6 / 18 | -0.199% | -1,79…+1,39% | -0.25 | 40% | 2 | -48 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 53 | 30 / 23 | +7.393% | -2,47…+17,26% | 1.47 | 93% | 27 | +3918 PLN |
| H3 wybicie 20 świec · akcje USA | 16 | 4 / 12 | -1.341% | -6,90…+4,21% | -0.47 | 32% | 4 | -215 USD |
| H3 wybicie 20 świec · krypto | 129 | 38 / 91 | -2.063% | -3,15…-0,97% | -3.71 | <1% | 38 | -2661 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 45 | 9 / 36 | -5.075% | -8,74…-1,41% | -2.71 | <1% | 9 | -2284 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.972% | -9,30…+21,24% | 0.77 | 78% | 24 | +4419 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 49 | 10 / 39 | -5.888% | -10,06…-1,72% | -2.77 | <1% | 10 | -2885 USD |
| H4 kup i sprzedaj naraz · krypto | 294 | 86 / 208 | -2.781% | -3,85…-1,71% | -5.1 | <1% | 83 | -8177 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 3 | 0 / 3 | -12.138% | -34,17…+9,90% | -1.08 | 14% | 0 | -364 USD |
| H5 powrót do średniej · GPW | 20 | 3 / 17 | -13.548% | -23,34…-3,75% | -2.71 | <1% | 3 | -2710 PLN |
| H5 powrót do średniej · akcje USA | 8 | 1 / 7 | -8.902% | -19,22…+1,41% | -1.69 | 5% | 1 | -712 USD |
| H5 powrót do średniej · krypto | 87 | 30 / 57 | -2.717% | -4,32…-1,12% | -3.33 | <1% | 30 | -2364 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 66 | 23 / 43 | +8.648% | -9,99…+27,29% | 0.91 | 82% | 20 | -664 USD, +6372 PLN |
| panika | 186 | 45 / 141 | -4.099% | -5,41…-2,79% | -6.15 | <1% | 40 | -3901 USD, -3079 EUR, -644 PLN |
| trend spadkowy | 711 | 223 / 488 | -2.648% | -3,50…-1,79% | -6.09 | <1% | 212 | -18456 USD, -371 PLN |
| trend wzrostowy | 48 | 12 / 36 | -6.425% | -10,77…-2,08% | -2.9 | <1% | 12 | -1412 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 7 | 6 / 1 | +3.057% | -0,35…+6,46% | 1.76 | 96% | 6 | +231 USD, -17 PLN |
| H1 przecięcie średnich · boczny | 2 | 0 / 2 | -10.237% | – | – | – | 0 | -205 USD |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.170% | -7,85…+1,51% | -1.33 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 83 | 21 / 62 | -2.533% | -5,21…+0,15% | -1.85 | 3% | 21 | -2185 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 4 | 2 / 2 | -1.011% | -26,41…+24,39% | -0.08 | 47% | 2 | -40 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.880% | -16,67…-5,09% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 46 | 11 / 35 | -7.018% | -10,50…-3,54% | -3.95 | <1% | 11 | -1799 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 21 | 9 / 12 | +12.666% | -11,18…+36,52% | 1.04 | 85% | 9 | +2660 PLN |
| H3 wybicie 20 świec · panika | 50 | 11 / 39 | -1.762% | -3,46…-0,06% | -2.03 | 2% | 7 | -360 USD, -48 EUR, -473 PLN |
| H3 wybicie 20 świec · trend spadkowy | 148 | 58 / 90 | -0.373% | -1,82…+1,07% | -0.51 | 31% | 55 | -2422 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 9 | 2 / 7 | -2.236% | -11,64…+7,17% | -0.47 | 32% | 2 | -63 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 31 | 10 / 21 | +15.577% | -19,73…+50,88% | 0.86 | 81% | 7 | -460 USD, +5289 PLN |
| H4 kup i sprzedaj naraz · panika | 88 | 25 / 63 | -4.035% | -5,95…-2,12% | -4.14 | <1% | 24 | -2483 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 328 | 100 / 228 | -2.535% | -3,89…-1,18% | -3.66 | <1% | 92 | -9150 USD, +835 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 30 | 6 / 24 | -9.291% | -14,74…-3,84% | -3.34 | <1% | 6 | -1253 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 99 | 27 / 72 | -4.892% | -6,94…-2,85% | -4.69 | <1% | 27 | -3130 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 100 | 0 / 100 | -5.333% | -6,61…-4,05% | -8.18 | <1% | 0 | -4261 USD, -643 EUR, -428 PLN |
| koszty | 122 | 0 / 122 | -2.158% | -2,65…-1,67% | -8.58 | <1% | 0 | -2105 USD, -348 EUR, -181 PLN |
| stop | 467 | 0 / 467 | -9.739% | -10,87…-8,60% | -16.81 | <1% | 0 | -29942 USD, -2369 EUR, -13168 PLN |
| sygnał | 19 | 0 / 19 | -6.480% | -9,56…-3,40% | -4.12 | <1% | 0 | -1038 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 85 | 21 / 64 | -4.973% | -8,07…-1,88% | -3.15 | <1% | 21 | -4227 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 40 | +0.162 pkt % | 0.54 | nie |
| H1 przecięcie średnich | kupno | 17 | -0.280 pkt % | -0.81 | nie |
| H1 przecięcie średnich | opcja | 40 | +1.894 pkt % | 0.58 | nie |
| H2 RSI odbicie | CFD | 22 | +0.055 pkt % | 0.22 | nie |
| H2 RSI odbicie | kupno | 11 | -0.292 pkt % | -0.74 | nie |
| H2 RSI odbicie | opcja | 22 | +2.040 pkt % | 0.47 | nie |
| H3 wybicie 20 świec | CFD | 78 | +0.183 pkt % | 1.43 | nie |
| H3 wybicie 20 świec | kupno | 41 | +0.017 pkt % | 0.1 | nie |
| H3 wybicie 20 świec | opcja | 78 | +7.327 pkt % | 1.85 | nie |
| H4 kup i sprzedaj naraz | CFD | 154 | +0.173 pkt % | 1.42 | nie |
| H4 kup i sprzedaj naraz | kupno | 83 | +0.092 pkt % | 0.65 | nie |
| H4 kup i sprzedaj naraz | opcja | 154 | +3.977 pkt % | 1.44 | nie |
| H5 powrót do średniej | CFD | 42 | +0.009 pkt % | 0.04 | nie |
| H5 powrót do średniej | kupno | 22 | -0.268 pkt % | -0.89 | nie |
| H5 powrót do średniej | opcja | 42 | +0.007 pkt % | 0.0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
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
- H4 kup i sprzedaj naraz | CFD: **zaszkodził**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 48833.6797 | -2.27% (-23 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48833.6797 | -2.48% (-25 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48833.6797 | +1.65% (+17 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1575.85 | -0.95% (-10 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1575.85 | -1.17% (-12 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1575.85 | +0.34% (+3 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.91 | -2.47% (-25 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.91 | -2.68% (-27 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.91 | +1.85% (+19 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7487 | -8.71% (-87 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7487 | -8.92% (-89 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7487 | +8.09% (+81 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 459.41 | -1.86% (-19 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 459.41 | -2.08% (-21 USD) |
| BNB-USD | CFD | spadek | 467.17 | 459.41 | +1.25% (+12 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0465 | -7.72% (-77 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0465 | -7.94% (-79 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0465 | +7.11% (+71 USD) |
| AAPL | kupno | wzrost | 346.89 | 339.91 | -2.11% (-21 USD) |
| AAPL | CFD | wzrost | 346.89 | 339.91 | -2.16% (-22 USD) |
| AAPL | CFD | spadek | 346.89 | 339.91 | +1.86% (+19 USD) |
| MSFT | kupno | wzrost | 465.9225 | 462.76 | -0.78% (-8 USD) |
| MSFT | CFD | wzrost | 465.9225 | 462.76 | -0.83% (-8 USD) |
| MSFT | CFD | spadek | 465.9225 | 462.76 | +0.53% (+5 USD) |
| NVDA | kupno | wzrost | 138.655 | 137.094 | -1.23% (-12 USD) |
| NVDA | CFD | wzrost | 138.655 | 137.094 | -1.28% (-13 USD) |
| NVDA | CFD | spadek | 138.655 | 137.094 | +0.97% (+10 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.015 | +0.21% (+2 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.015 | +0.16% (+2 USD) |
| AMZN | CFD | spadek | 272.18 | 273.015 | -0.46% (-5 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.93 | -1.12% (-11 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.93 | -1.17% (-12 USD) |
| TSLA | CFD | spadek | 388.907 | 384.93 | +0.87% (+9 USD) |
| META | kupno | wzrost | 726.67 | 708.58 | -2.59% (-26 USD) |
| META | CFD | wzrost | 726.67 | 708.58 | -2.64% (-26 USD) |
| META | CFD | spadek | 726.67 | 708.58 | +2.34% (+23 USD) |
| JPM | kupno | wzrost | 310.37 | 308.8164 | -0.60% (-6 USD) |
| JPM | CFD | wzrost | 310.37 | 308.8164 | -0.65% (-7 USD) |
| JPM | CFD | spadek | 310.37 | 308.8164 | +0.35% (+4 USD) |
| XOM | kupno | wzrost | 161.56 | 162.08 | +0.22% (+2 USD) |
| XOM | CFD | wzrost | 161.56 | 162.08 | +0.17% (+2 USD) |
| XOM | CFD | spadek | 161.56 | 162.08 | -0.47% (-5 USD) |
| SPY | kupno | wzrost | 736.57 | 731.9 | -0.73% (-7 USD) |
| SPY | CFD | wzrost | 736.57 | 731.9 | -0.75% (-7 USD) |
| SPY | CFD | spadek | 736.57 | 731.9 | +0.52% (+5 USD) |
| QQQ | kupno | wzrost | 676.042 | 671.25 | -0.81% (-8 USD) |
| QQQ | CFD | wzrost | 676.042 | 671.25 | -0.82% (-8 USD) |
| QQQ | CFD | spadek | 676.042 | 671.25 | +0.60% (+6 USD) |
| IWM | kupno | wzrost | 267.23 | 263.18 | -1.62% (-16 USD) |
| IWM | CFD | wzrost | 267.23 | 263.18 | -1.63% (-16 USD) |
| IWM | CFD | spadek | 267.23 | 263.18 | +1.40% (+14 USD) |
| GLD | kupno | wzrost | 328.95 | 322.695 | -2.00% (-20 USD) |
| GLD | CFD | wzrost | 328.95 | 322.695 | -2.01% (-20 USD) |
| GLD | CFD | spadek | 328.95 | 322.695 | +1.79% (+18 USD) |
| TLT | kupno | wzrost | 79.748 | 79.28 | -0.69% (-7 USD) |
| TLT | CFD | wzrost | 79.748 | 79.28 | -0.70% (-7 USD) |
| TLT | CFD | spadek | 79.748 | 79.28 | +0.48% (+5 USD) |
| EEM | kupno | wzrost | 56.26 | 56.455 | +0.25% (+2 USD) |
| EEM | CFD | wzrost | 56.26 | 56.455 | +0.24% (+2 USD) |
| EEM | CFD | spadek | 56.26 | 56.455 | -0.46% (-5 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 173.14 | +1.02% (+10 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 173.14 | +1.06% (+11 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 173.14 | -1.37% (-14 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.385 | +0.81% (+8 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.385 | +0.86% (+9 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.385 | -1.17% (-12 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 755.94 | +0.79% (+8 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 755.94 | +0.83% (+8 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 755.94 | -1.14% (-11 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.3 | +2.74% (+27 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.3 | +2.89% (+29 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.3 | -3.40% (-34 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 131.42 | +4.52% (+45 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 131.42 | +4.66% (+47 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 131.42 | -5.18% (-52 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.8 | +1.38% (+14 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.8 | +1.52% (+15 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.8 | -2.03% (-20 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.1 | +1.76% (+18 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.1 | +1.90% (+19 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.1 | -2.42% (-24 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 304.8 | -1.89% (-19 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 304.8 | -1.74% (-17 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 304.8 | +1.23% (+12 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 75.65 | -0.07% (-1 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 75.65 | +0.07% (+1 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 75.65 | -0.59% (-6 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32920.0 | +1.08% (+11 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32920.0 | +1.22% (+12 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32920.0 | -1.74% (-17 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.55 | +0.16% (+2 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.55 | +0.31% (+3 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.55 | -0.82% (-8 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.8 | +2.13% (+21 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.8 | +2.28% (+23 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.8 | -2.79% (-28 PLN) |
- Suma długich w USD: -463
- Suma długich w EUR: +17
- Suma długich w PLN: +72

To nie jest porada inwestycyjna.