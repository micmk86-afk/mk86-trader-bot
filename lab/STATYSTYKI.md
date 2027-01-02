# Laboratorium na papierze: stan na 2027-01-02 03:19 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 1281, na zysk: 400, na stratę: 881; pozycji, które były na minusie i zamknęły się na plusie: 377.**

**Wyłączone pomysły** (zasada: po 30 transakcjach średnio < 0 i t < −2; ich dalsze transakcje poniżej osobno, poza głównymi tabelami): H1 przecięcie średnich | kupno (od 2027-01-01), H2 RSI odbicie | CFD (od 2026-12-30), H2 RSI odbicie | opcja (od 2026-12-30), H3 wybicie 20 świec | kupno (od 2026-12-29), H4 kup i sprzedaj naraz | kupno (od 2026-12-28), H5 powrót do średniej | CFD (od 2026-12-28), H5 powrót do średniej | kupno (od 2026-12-30), H5 powrót do średniej | opcja (od 2026-12-28)

### Wyłączone – co by było dalej
| pomysł | typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | kupno | 3 | 0 / 3 | -2.070% | -2,18…-1,96% | -37.94 | <1% | 0 | -62 USD |
| H2 RSI odbicie | CFD | 14 | 5 / 9 | -0.181% | -1,05…+0,68% | -0.41 | 34% | 5 | -25 USD |
| H2 RSI odbicie | opcja | 14 | 5 / 9 | -6.379% | -18,15…+5,40% | -1.06 | 14% | 5 | -893 USD |
| H3 wybicie 20 świec | kupno | 41 | 8 / 33 | -0.922% | -1,30…-0,55% | -4.83 | <1% | 7 | -303 USD, -38 EUR, -37 PLN |
| H4 kup i sprzedaj naraz | kupno | 117 | 19 / 98 | -1.323% | -1,54…-1,11% | -12.12 | <1% | 16 | -1577 USD, -30 EUR, +59 PLN |
| H5 powrót do średniej | CFD | 59 | 24 / 35 | -0.313% | -0,59…-0,04% | -2.24 | 1% | 24 | -146 USD, -39 PLN |
| H5 powrót do średniej | kupno | 16 | 1 / 15 | -1.824% | -2,23…-1,42% | -8.75 | <1% | 1 | -292 USD |
| H5 powrót do średniej | opcja | 59 | 21 / 38 | -10.866% | -14,93…-6,80% | -5.24 | <1% | 21 | -5273 USD, -1138 PLN |

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 16 | 11 / 5 | -0.653% | -8,25…+6,95% | -0.17 | 43% | 11 | -88 USD, -17 PLN |
| H1 przecięcie średnich | 188 | 51 / 137 | -2.594% | -4,52…-0,67% | -2.64 | <1% | 48 | -4960 USD, +83 PLN |
| H2 RSI odbicie | 81 | 15 / 66 | -7.529% | -10,82…-4,24% | -4.48 | <1% | 15 | -2760 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 324 | 120 / 204 | +0.091% | -1,92…+2,11% | 0.09 | 54% | 109 | -3109 USD, -10 EUR, +3414 PLN |
| H4 kup i sprzedaj naraz | 582 | 186 / 396 | -2.509% | -4,68…-0,33% | -2.26 | 1% | 177 | -18095 USD, -868 EUR, +4360 PLN |
| H5 powrót do średniej | 90 | 17 / 73 | -5.420% | -7,97…-2,87% | -4.16 | <1% | 17 | -2404 USD, -732 EUR, -1742 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 568 | 203 / 365 | -0.258% | -0,36…-0,16% | -5.16 | <1% | 192 | -1295 USD, -48 EUR, -124 PLN |
| kupno | 145 | 23 / 122 | -1.357% | -1,55…-1,17% | -13.98 | <1% | 21 | -1971 USD, -43 EUR, +45 PLN |
| opcja | 568 | 174 / 394 | -4.724% | -7,39…-2,06% | -3.48 | <1% | 164 | -28149 USD, -2921 EUR, +4241 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 4 | 1 / 3 | -0.063% | -0,27…+0,14% | -0.6 | 27% | 0 | -3 EUR |
| ETF USA | 12 | 2 / 10 | -0.380% | -0,75…-0,01% | -2.01 | 2% | 1 | -46 USD |
| akcje USA | 11 | 2 / 9 | -0.590% | -0,97…-0,21% | -3.01 | <1% | 0 | -65 USD |
| krypto | 110 | 37 / 73 | -0.482% | -0,70…-0,26% | -4.29 | <1% | 14 | -530 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 50 | 9 / 41 | -6.023% | -8,96…-3,08% | -4.02 | <1% | 5 | -3011 EUR |
| ETF USA | 120 | 41 / 79 | -2.873% | -5,87…+0,12% | -1.88 | 3% | 41 | -3448 USD |
| GPW | 136 | 56 / 80 | +3.060% | -6,44…+12,56% | 0.63 | 74% | 47 | +4162 PLN |
| akcje USA | 143 | 51 / 92 | -2.799% | -5,61…+0,01% | -1.95 | 3% | 51 | -4003 USD |
| krypto | 832 | 243 / 589 | -2.880% | -3,57…-2,19% | -8.23 | <1% | 233 | -23964 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 283 | 119 / 164 | -0.068% | -0,21…+0,08% | -0.92 | 18% | 116 | +117 USD, -57 EUR, -252 PLN |
| CFD · wzrost | 285 | 84 / 201 | -0.447% | -0,58…-0,32% | -6.79 | <1% | 76 | -1412 USD, +9 EUR, +128 PLN |
| kupno · wzrost | 145 | 23 / 122 | -1.357% | -1,55…-1,17% | -13.98 | <1% | 21 | -1971 USD, -43 EUR, +45 PLN |
| opcja · spadek | 283 | 102 / 181 | -4.652% | -7,21…-2,09% | -3.56 | <1% | 100 | -1566 USD, -2809 EUR, -8788 PLN |
| opcja · wzrost | 285 | 72 / 213 | -4.795% | -9,46…-0,13% | -2.01 | 2% | 64 | -26583 USD, -112 EUR, +13029 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · ETF USA | 6 | 2 / 4 | -8.670% | -26,92…+9,58% | -0.93 | 18% | 2 | -520 USD |
| D3 RSI(2) skrajny · GPW | 2 | 1 / 1 | -0.845% | – | – | – | 1 | -17 PLN |
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +6.466% | – | – | – | 2 | +129 USD |
| D3 RSI(2) skrajny · krypto | 6 | 6 / 0 | +5.054% | -0,71…+10,82% | 1.72 | 96% | 6 | +303 USD |
| H1 przecięcie średnich · ETF USA | 17 | 8 / 9 | +1.267% | -7,10…+9,63% | 0.3 | 62% | 8 | +215 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 15 | 6 / 9 | +0.488% | -11,02…+12,00% | 0.08 | 53% | 6 | +73 USD |
| H1 przecięcie średnich · krypto | 151 | 34 / 117 | -3.476% | -5,33…-1,62% | -3.67 | <1% | 31 | -5248 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · ETF USA | 12 | 1 / 11 | -8.132% | -15,47…-0,79% | -2.17 | 2% | 1 | -976 USD |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 10 | 2 / 8 | -7.513% | -15,10…+0,07% | -1.94 | 3% | 2 | -751 USD |
| H2 RSI odbicie · krypto | 31 | 9 / 22 | -3.333% | -6,12…-0,55% | -2.35 | <1% | 9 | -1033 USD |
| H3 wybicie 20 świec · ETF Europa | 20 | 6 / 14 | -0.051% | -1,96…+1,86% | -0.05 | 48% | 2 | -10 EUR |
| H3 wybicie 20 świec · ETF USA | 26 | 13 / 13 | +1.865% | -4,33…+8,05% | 0.59 | 72% | 13 | +485 USD |
| H3 wybicie 20 świec · GPW | 45 | 26 / 19 | +7.588% | -4,52…+19,70% | 1.23 | 89% | 23 | +3414 PLN |
| H3 wybicie 20 świec · akcje USA | 41 | 18 / 23 | -0.610% | -4,61…+3,39% | -0.3 | 38% | 18 | -250 USD |
| H3 wybicie 20 świec · krypto | 192 | 57 / 135 | -1.741% | -3,12…-0,36% | -2.48 | <1% | 53 | -3343 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 12 | 3 / 9 | -7.229% | -13,35…-1,11% | -2.32 | 1% | 3 | -868 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 56 | 17 / 39 | -4.655% | -9,10…-0,21% | -2.05 | 2% | 17 | -2607 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 23 / 37 | +7.267% | -11,58…+26,11% | 0.76 | 78% | 17 | +4360 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 70 | 23 / 47 | -4.458% | -8,95…+0,03% | -1.95 | 3% | 23 | -3120 USD |
| H4 kup i sprzedaj naraz · krypto | 384 | 120 / 264 | -3.221% | -4,24…-2,20% | -6.2 | <1% | 117 | -12367 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 3 | 0 / 3 | -1.496% | -1,63…-1,36% | -22.18 | <1% | 0 | -45 USD |
| H5 powrót do średniej · GPW | 8 | 0 / 8 | -21.778% | -42,52…-1,03% | -2.06 | 2% | 0 | -1742 PLN |
| H5 powrót do średniej · akcje USA | 5 | 0 / 5 | -1.673% | -2,39…-0,96% | -4.59 | <1% | 0 | -84 USD |
| H5 powrót do średniej · krypto | 68 | 17 / 51 | -3.346% | -5,08…-1,61% | -3.77 | <1% | 17 | -2275 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 62 | 24 / 38 | +8.782% | -11,26…+28,82% | 0.86 | 81% | 22 | -652 USD, +6097 PLN |
| panika | 202 | 57 / 145 | -3.727% | -5,09…-2,36% | -5.34 | <1% | 50 | -3829 USD, -3011 EUR, -687 PLN |
| trend spadkowy | 959 | 300 / 659 | -2.644% | -3,46…-1,82% | -6.32 | <1% | 286 | -25748 USD, +392 PLN |
| trend wzrostowy | 58 | 19 / 39 | -4.872% | -9,33…-0,41% | -2.14 | 2% | 19 | -1186 USD, -1640 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · trend spadkowy | 16 | 11 / 5 | -0.653% | -8,25…+6,95% | -0.17 | 43% | 11 | -88 USD, -17 PLN |
| H1 przecięcie średnich · boczny | 7 | 2 / 5 | -3.166% | -12,89…+6,56% | -0.64 | 26% | 2 | -222 USD |
| H1 przecięcie średnich · panika | 27 | 10 / 17 | -1.656% | -5,64…+2,33% | -0.81 | 21% | 10 | -447 USD |
| H1 przecięcie średnich · trend spadkowy | 148 | 37 / 111 | -2.657% | -4,87…-0,45% | -2.36 | <1% | 34 | -4015 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 6 | 2 / 4 | -4.607% | -22,18…+12,96% | -0.51 | 31% | 2 | -276 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.883% | -16,67…-5,10% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 57 | 12 / 45 | -6.411% | -9,35…-3,47% | -4.27 | <1% | 12 | -2225 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 5 | 1 / 4 | -6.087% | -14,94…+2,77% | -1.35 | 9% | 1 | -304 USD |
| H3 wybicie 20 świec · boczny | 19 | 11 / 8 | +13.048% | -14,63…+40,73% | 0.92 | 82% | 11 | +272 USD, +2207 PLN |
| H3 wybicie 20 świec · panika | 58 | 17 / 41 | -1.317% | -3,38…+0,74% | -1.25 | 11% | 11 | -246 USD, -10 EUR, -508 PLN |
| H3 wybicie 20 świec · trend spadkowy | 232 | 86 / 146 | -0.615% | -2,13…+0,90% | -0.79 | 21% | 81 | -3280 USD, +1853 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 15 | 6 / 9 | +0.051% | -7,59…+7,70% | 0.01 | 50% | 6 | +145 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 30 | 9 / 21 | +15.285% | -21,34…+51,91% | 0.82 | 79% | 7 | -702 USD, +5288 PLN |
| H4 kup i sprzedaj naraz · panika | 86 | 28 / 58 | -4.157% | -6,26…-2,06% | -3.88 | <1% | 27 | -2529 USD, -868 EUR, -179 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 436 | 139 / 297 | -3.070% | -4,37…-1,77% | -4.64 | <1% | 133 | -14138 USD, +754 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 30 | 10 / 20 | -7.428% | -14,23…-0,62% | -2.14 | 2% | 10 | -726 USD, -1502 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 16 | 2 / 14 | -6.930% | -11,95…-1,91% | -2.7 | <1% | 2 | -376 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 70 | 15 / 55 | -4.078% | -6,07…-2,09% | -4.02 | <1% | 15 | -2003 USD, -852 PLN |
| H5 powrót do średniej · trend wzrostowy | 2 | 0 / 2 | -1.226% | – | – | – | 0 | -25 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 135 | 0 / 135 | -6.200% | -7,35…-5,05% | -10.6 | <1% | 0 | -7318 USD, -631 EUR, -421 PLN |
| koszty | 124 | 0 / 124 | -2.348% | -2,87…-1,83% | -8.83 | <1% | 0 | -2491 USD, -292 EUR, -128 PLN |
| stop | 597 | 0 / 597 | -10.385% | -11,38…-9,39% | -20.41 | <1% | 0 | -47201 USD, -2369 EUR, -12430 PLN |
| sygnał | 25 | 0 / 25 | -6.092% | -8,78…-3,40% | -4.44 | <1% | 0 | -1330 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 143 | 51 / 92 | -2.799% | -5,61…+0,01% | -1.95 | 3% | 51 | -4003 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +2.659 pkt % | 0 | nie |
| D3 RSI(2) skrajny | kupno | 1 | +2.559 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +24.355 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 70 | +0.114 pkt % | 0.59 | nie |
| H1 przecięcie średnich | kupno | 27 | -0.062 pkt % | -0.21 | nie |
| H1 przecięcie średnich | opcja | 70 | +1.208 pkt % | 0.52 | nie |
| H2 RSI odbicie | CFD | 24 | +0.178 pkt % | 0.77 | nie |
| H2 RSI odbicie | kupno | 21 | +0.021 pkt % | 0.08 | nie |
| H2 RSI odbicie | opcja | 24 | +3.075 pkt % | 0.77 | nie |
| H3 wybicie 20 świec | CFD | 138 | -0.022 pkt % | -0.17 | nie |
| H3 wybicie 20 świec | kupno | 24 | -0.158 pkt % | -0.62 | nie |
| H3 wybicie 20 świec | opcja | 138 | +3.005 pkt % | 1.1 | nie |
| H4 kup i sprzedaj naraz | CFD | 239 | -0.066 pkt % | -0.63 | nie |
| H4 kup i sprzedaj naraz | kupno | 29 | -0.038 pkt % | -0.12 | nie |
| H4 kup i sprzedaj naraz | opcja | 239 | +1.053 pkt % | 0.51 | nie |
| H5 powrót do średniej | CFD | 28 | -0.408 pkt % | -1.52 | nie |
| H5 powrót do średniej | kupno | 28 | -0.095 pkt % | -0.33 | nie |
| H5 powrót do średniej | opcja | 28 | -4.779 pkt % | -1.58 | nie |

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
- H4 kup i sprzedaj naraz | opcja: **zaszkodził**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 47161.6602 | -5.61% (-56 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 47161.6602 | -5.89% (-59 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 47161.6602 | +4.94% (+49 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1542.64 | -3.04% (-30 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1542.64 | -3.31% (-33 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1542.64 | +2.36% (+24 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 57.86 | -5.81% (-58 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 57.86 | -6.09% (-61 USD) |
| SOL-USD | CFD | spadek | 61.3 | 57.86 | +5.13% (+51 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7215 | -12.02% (-120 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7215 | -12.30% (-123 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7215 | +11.34% (+113 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 447.95 | -4.37% (-44 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 447.95 | -4.65% (-46 USD) |
| BNB-USD | CFD | spadek | 467.44 | 447.95 | +3.69% (+37 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0438 | -13.10% (-131 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0438 | -13.37% (-134 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0438 | +12.42% (+124 USD) |
| AAPL | kupno | wzrost | 346.89 | 337.33 | -2.86% (-29 USD) |
| AAPL | CFD | wzrost | 346.89 | 337.33 | -2.94% (-29 USD) |
| AAPL | CFD | spadek | 346.89 | 337.33 | +2.57% (+26 USD) |
| MSFT | kupno | wzrost | 465.9225 | 457.31 | -1.95% (-19 USD) |
| MSFT | CFD | wzrost | 465.9225 | 457.31 | -2.03% (-20 USD) |
| MSFT | CFD | spadek | 465.9225 | 457.31 | +1.67% (+17 USD) |
| NVDA | kupno | wzrost | 137.878 | 134.85 | -2.30% (-23 USD) |
| NVDA | CFD | wzrost | 137.878 | 134.85 | -2.38% (-24 USD) |
| NVDA | CFD | spadek | 137.878 | 134.85 | +2.01% (+20 USD) |
| AMZN | kupno | wzrost | 272.18 | 270.02 | -0.89% (-9 USD) |
| AMZN | CFD | wzrost | 272.18 | 270.02 | -0.98% (-10 USD) |
| AMZN | CFD | spadek | 272.18 | 270.02 | +0.61% (+6 USD) |
| TSLA | kupno | wzrost | 388.907 | 389.99 | +0.18% (+2 USD) |
| TSLA | CFD | wzrost | 388.907 | 389.99 | +0.10% (+1 USD) |
| TSLA | CFD | spadek | 388.907 | 389.99 | -0.46% (-5 USD) |
| META | kupno | wzrost | 726.67 | 703.13 | -3.34% (-33 USD) |
| META | CFD | wzrost | 726.67 | 703.13 | -3.42% (-34 USD) |
| META | CFD | spadek | 726.67 | 703.13 | +3.06% (+31 USD) |
| JPM | kupno | wzrost | 310.37 | 305.29 | -1.74% (-17 USD) |
| JPM | CFD | wzrost | 310.37 | 305.29 | -1.82% (-18 USD) |
| JPM | CFD | spadek | 310.37 | 305.29 | +1.45% (+15 USD) |
| XOM | kupno | wzrost | 161.3 | 163.73 | +1.41% (+14 USD) |
| XOM | CFD | wzrost | 161.3 | 163.73 | +1.32% (+13 USD) |
| XOM | CFD | spadek | 161.3 | 163.73 | -1.69% (-17 USD) |
| SPY | kupno | wzrost | 736.55 | 723.41 | -1.88% (-19 USD) |
| SPY | CFD | wzrost | 736.55 | 723.41 | -1.93% (-19 USD) |
| SPY | CFD | spadek | 736.55 | 723.41 | +1.64% (+16 USD) |
| QQQ | kupno | wzrost | 676.042 | 662.52 | -2.10% (-21 USD) |
| QQQ | CFD | wzrost | 676.042 | 662.52 | -2.14% (-21 USD) |
| QQQ | CFD | spadek | 676.042 | 662.52 | +1.86% (+19 USD) |
| IWM | kupno | wzrost | 267.23 | 259.94 | -2.83% (-28 USD) |
| IWM | CFD | wzrost | 267.23 | 259.94 | -2.87% (-29 USD) |
| IWM | CFD | spadek | 267.23 | 259.94 | +2.59% (+26 USD) |
| GLD | kupno | wzrost | 328.95 | 326.88 | -0.73% (-7 USD) |
| GLD | CFD | wzrost | 328.95 | 326.88 | -0.77% (-8 USD) |
| GLD | CFD | spadek | 328.95 | 326.88 | +0.49% (+5 USD) |
| TLT | kupno | wzrost | 79.748 | 77.79 | -2.56% (-26 USD) |
| TLT | CFD | wzrost | 79.748 | 77.79 | -2.60% (-26 USD) |
| TLT | CFD | spadek | 79.748 | 77.79 | +2.31% (+23 USD) |
| EEM | kupno | wzrost | 56.26 | 56.42 | +0.18% (+2 USD) |
| EEM | CFD | wzrost | 56.26 | 56.42 | +0.14% (+1 USD) |
| EEM | CFD | spadek | 56.26 | 56.42 | -0.43% (-4 USD) |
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
| PKO.WA | CFD | wzrost | 105.0 | 108.3 | +2.88% (+29 PLN) |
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
| CDR.WA | CFD | wzrost | 309.4 | 304.8 | -1.75% (-17 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 304.8 | +1.23% (+12 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 75.65 | -0.07% (-1 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 75.65 | +0.07% (+1 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 75.65 | -0.59% (-6 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32920.0 | +1.08% (+11 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32920.0 | +1.22% (+12 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32920.0 | -1.74% (-17 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.55 | +0.16% (+2 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.55 | +0.30% (+3 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.55 | -0.82% (-8 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.78 | +2.11% (+21 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.78 | +2.25% (+23 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.78 | -2.77% (-28 PLN) |
- Suma długich w USD: -757
- Suma długich w EUR: +17
- Suma długich w PLN: +71

To nie jest porada inwestycyjna.