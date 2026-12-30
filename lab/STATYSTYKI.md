# Laboratorium na papierze: stan na 2026-12-30 09:35 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 892, na zysk: 277, na stratę: 615; pozycji, które były na minusie i zamknęły się na plusie: 262.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 5 | 3 / 2 | +1.174% | -4,08…+6,43% | 0.44 | 67% | 3 | +131 USD, -72 PLN |
| H1 przecięcie średnich | 93 | 22 / 71 | -3.341% | -5,60…-1,08% | -2.9 | <1% | 22 | -3190 USD, +83 PLN |
| H2 RSI odbicie | 55 | 10 / 45 | -8.969% | -13,13…-4,80% | -4.22 | <1% | 10 | -1465 USD, -1175 EUR, -2293 PLN |
| H3 wybicie 20 świec | 193 | 72 / 121 | +1.101% | -1,71…+3,91% | 0.77 | 78% | 69 | -2814 USD, -235 EUR, +5173 PLN |
| H4 kup i sprzedaj naraz | 434 | 139 / 295 | -1.486% | -4,25…+1,28% | -1.05 | 15% | 127 | -10579 USD, -897 EUR, +5027 PLN |
| H5 powrót do średniej | 112 | 31 / 81 | -5.396% | -7,76…-3,04% | -4.48 | <1% | 31 | -2463 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 357 | 130 / 227 | -0.251% | -0,37…-0,13% | -4.21 | <1% | 124 | -717 USD, -51 EUR, -127 PLN |
| kupno | 178 | 36 / 142 | -1.191% | -1,37…-1,01% | -13.09 | <1% | 32 | -2168 USD, -96 EUR, +143 PLN |
| opcja | 357 | 111 / 246 | -4.295% | -8,16…-0,43% | -2.18 | 1% | 106 | -17495 USD, -2893 EUR, +5053 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.376% | -0,66…-0,09% | -2.59 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 123 | 37 / 86 | -0.567% | -0,75…-0,38% | -6.08 | <1% | 14 | -697 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 49 | 5 / 44 | -6.203% | -8,99…-3,42% | -4.36 | <1% | 5 | -3039 EUR |
| ETF USA | 41 | 11 / 30 | -4.002% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 142 | 65 / 77 | +3.570% | -5,43…+12,57% | 0.78 | 78% | 53 | +5069 PLN |
| akcje USA | 67 | 14 / 53 | -5.831% | -9,23…-2,43% | -3.36 | <1% | 14 | -3906 USD |
| krypto | 593 | 182 / 411 | -2.501% | -3,21…-1,80% | -6.96 | <1% | 179 | -14833 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 179 | 68 / 111 | -0.122% | -0,29…+0,05% | -1.41 | 8% | 66 | +153 USD, -52 EUR, -319 PLN |
| CFD · wzrost | 178 | 62 / 116 | -0.380% | -0,54…-0,22% | -4.67 | <1% | 58 | -870 USD, +2 EUR, +192 PLN |
| kupno · wzrost | 178 | 36 / 142 | -1.191% | -1,37…-1,01% | -13.09 | <1% | 32 | -2168 USD, -96 EUR, +143 PLN |
| opcja · spadek | 179 | 57 / 122 | -8.768% | -11,74…-5,79% | -5.78 | <1% | 56 | -2896 USD, -2587 EUR, -10212 PLN |
| opcja · wzrost | 178 | 54 / 124 | +0.203% | -6,90…+7,31% | 0.06 | 52% | 50 | -14600 USD, -305 EUR, +15266 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · krypto | 3 | 3 / 0 | +4.356% | -1,02…+9,74% | 1.59 | 94% | 3 | +131 USD |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 81 | 19 / 62 | -2.936% | -5,20…-0,68% | -2.55 | <1% | 19 | -2378 USD |
| H2 RSI odbicie · ETF Europa | 10 | 0 / 10 | -11.746% | -19,38…-4,11% | -3.02 | <1% | 0 | -1175 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 6 | 1 / 5 | -8.641% | -19,83…+2,55% | -1.51 | 7% | 1 | -518 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.506% | -6,70…-0,31% | -2.15 | 2% | 9 | -947 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 41 | 30 / 11 | +12.617% | +0,50…+24,73% | 2.04 | 98% | 27 | +5173 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.763% | -8,04…+0,51% | -1.72 | 4% | 2 | -527 USD |
| H3 wybicie 20 świec · krypto | 114 | 36 / 78 | -2.033% | -3,28…-0,78% | -3.19 | <1% | 36 | -2317 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.044% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 66 | 32 / 34 | +7.617% | -9,45…+24,68% | 0.87 | 81% | 23 | +5027 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.288% | -10,13…-0,45% | -2.14 | 2% | 10 | -2115 USD |
| H4 kup i sprzedaj naraz · krypto | 283 | 85 / 198 | -2.562% | -3,65…-1,47% | -4.62 | <1% | 82 | -7251 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 85 | 30 / 55 | -2.437% | -4,04…-0,83% | -2.98 | <1% | 30 | -2071 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 39 | 19 / 20 | +18.934% | -12,11…+49,98% | 1.2 | 88% | 16 | -276 USD, +7660 PLN |
| panika | 170 | 41 / 129 | -4.230% | -5,61…-2,85% | -6.0 | <1% | 40 | -3508 USD, -3039 EUR, -644 PLN |
| trend spadkowy | 642 | 209 / 433 | -2.346% | -3,23…-1,46% | -5.17 | <1% | 198 | -14785 USD, -275 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.497% | -12,80…-4,20% | -3.87 | <1% | 8 | -1811 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 3 | 3 / 0 | +4.356% | -1,02…+9,74% | 1.59 | 94% | 3 | +131 USD |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.171% | -7,88…+1,54% | -1.32 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 74 | 17 / 57 | -2.992% | -5,50…-0,48% | -2.34 | <1% | 17 | -2297 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 13 | 0 / 13 | -10.814% | -17,08…-4,55% | -3.38 | <1% | 0 | -231 USD, -1175 EUR |
| H2 RSI odbicie · trend spadkowy | 38 | 9 / 29 | -6.851% | -10,61…-3,09% | -3.57 | <1% | 9 | -1201 USD, -1403 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +43.494% | -5,53…+92,52% | 1.74 | 96% | 9 | +3914 PLN |
| H3 wybicie 20 świec · panika | 41 | 7 / 34 | -2.440% | -4,35…-0,53% | -2.51 | <1% | 7 | -292 USD, -235 EUR, -473 PLN |
| H3 wybicie 20 świec · trend spadkowy | 136 | 56 / 80 | -0.203% | -1,78…+1,37% | -0.25 | 40% | 53 | -2146 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 22 | 10 / 12 | +25.430% | -23,96…+74,82% | 1.01 | 84% | 7 | -276 USD, +5870 PLN |
| H4 kup i sprzedaj naraz · panika | 83 | 25 / 58 | -3.888% | -5,89…-1,89% | -3.81 | <1% | 24 | -2159 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 302 | 98 / 204 | -2.072% | -3,50…-0,65% | -2.85 | <1% | 90 | -7118 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 89 | 26 / 63 | -4.315% | -6,39…-2,23% | -4.07 | <1% | 26 | -2154 USD, -1686 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 90 | 0 / 90 | -5.665% | -7,06…-4,27% | -7.95 | <1% | 0 | -4027 USD, -643 EUR, -428 PLN |
| koszty | 111 | 0 / 111 | -2.241% | -2,80…-1,68% | -7.86 | <1% | 0 | -2082 USD, -334 EUR, -72 PLN |
| stop | 395 | 0 / 395 | -9.739% | -10,99…-8,49% | -15.27 | <1% | 0 | -24993 USD, -2143 EUR, -11332 PLN |
| sygnał | 19 | 0 / 19 | -5.880% | -8,86…-2,90% | -3.86 | <1% | 0 | -924 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 67 | 14 / 53 | -5.831% | -9,23…-2,43% | -3.36 | <1% | 14 | -3906 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 33 | +0.306 pkt % | 0.87 | nie |
| H1 przecięcie średnich | kupno | 14 | -0.070 pkt % | -0.19 | nie |
| H1 przecięcie średnich | opcja | 33 | +3.321 pkt % | 0.86 | nie |
| H2 RSI odbicie | CFD | 19 | -0.189 pkt % | -0.83 | nie |
| H2 RSI odbicie | kupno | 9 | -0.354 pkt % | -0.73 | nie |
| H2 RSI odbicie | opcja | 19 | -2.514 pkt % | -0.96 | nie |
| H3 wybicie 20 świec | CFD | 67 | +0.112 pkt % | 0.87 | nie |
| H3 wybicie 20 świec | kupno | 30 | -0.141 pkt % | -1.0 | nie |
| H3 wybicie 20 świec | opcja | 67 | +2.035 pkt % | 0.64 | nie |
| H4 kup i sprzedaj naraz | CFD | 138 | +0.215 pkt % | 1.85 | nie |
| H4 kup i sprzedaj naraz | kupno | 69 | +0.071 pkt % | 0.46 | nie |
| H4 kup i sprzedaj naraz | opcja | 138 | +2.487 pkt % | 1.77 | nie |
| H5 powrót do średniej | CFD | 40 | +0.077 pkt % | 0.35 | nie |
| H5 powrót do średniej | kupno | 19 | -0.187 pkt % | -0.6 | nie |
| H5 powrót do średniej | opcja | 40 | +0.805 pkt % | 0.34 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48777.9414 | -2.37% (-24 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48777.9414 | -2.58% (-26 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48777.9414 | +1.76% (+18 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1577.4 | -0.85% (-8 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1577.4 | -1.05% (-11 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1577.4 | +0.24% (+2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.67 | -1.23% (-12 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.67 | -1.44% (-14 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.67 | +0.62% (+6 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7572 | -7.66% (-77 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7572 | -7.86% (-79 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7572 | +7.05% (+70 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 460.82 | -1.62% (-16 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 460.82 | -1.82% (-18 USD) |
| BNB-USD | CFD | spadek | 467.44 | 460.82 | +1.01% (+10 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0468 | -6.97% (-70 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0468 | -7.17% (-72 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0468 | +6.36% (+64 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 172.86 | +0.85% (+9 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.86 | +0.90% (+9 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.86 | -1.20% (-12 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.165 | +0.65% (+6 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.165 | +0.70% (+7 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.165 | -1.00% (-10 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 754.16 | +0.55% (+5 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 754.16 | +0.60% (+6 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 754.16 | -0.90% (-9 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.84 | +3.26% (+33 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.84 | +3.41% (+34 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.84 | -3.91% (-39 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 133.5 | +6.18% (+62 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 133.5 | +6.33% (+63 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 133.5 | -6.83% (-68 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.56 | +2.50% (+25 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.56 | +2.65% (+26 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.56 | -3.15% (-31 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 242.05 | +2.16% (+22 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 242.05 | +2.31% (+23 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 242.05 | -2.81% (-28 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.8 | -1.24% (-12 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.8 | -1.09% (-11 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.8 | +0.59% (+6 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 75.3 | -0.53% (-5 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 75.3 | -0.38% (-4 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 75.3 | -0.12% (-1 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32880.0 | +0.96% (+10 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32880.0 | +1.11% (+11 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32880.0 | -1.61% (-16 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.12 | +1.69% (+17 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.12 | +1.84% (+18 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.12 | -2.34% (-23 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.17 | +2.57% (+26 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.17 | +2.72% (+27 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.17 | -3.22% (-32 PLN) |
- Suma długich w USD: -319
- Suma długich w EUR: +11
- Suma długich w PLN: +130

To nie jest porada inwestycyjna.