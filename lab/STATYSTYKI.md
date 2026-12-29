# Laboratorium na papierze: stan na 2026-12-29 14:23 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 675, na zysk: 223, na stratę: 452; pozycji, które były na minusie i zamknęły się na plusie: 208.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 76 | 20 / 56 | -2.513% | -4,92…-0,10% | -2.05 | 2% | 20 | -1993 USD, +83 PLN |
| H2 RSI odbicie | 39 | 6 / 33 | -9.909% | -15,30…-4,52% | -3.6 | <1% | 6 | -840 USD, -732 EUR, -2292 PLN |
| H3 wybicie 20 świec | 147 | 61 / 86 | +0.538% | -2,16…+3,23% | 0.39 | 65% | 58 | -2047 USD, -108 EUR, +2945 PLN |
| H4 kup i sprzedaj naraz | 316 | 111 / 205 | -1.458% | -4,11…+1,19% | -1.08 | 14% | 99 | -4741 USD, -897 EUR, +1032 PLN |
| H5 powrót do średniej | 95 | 25 / 70 | -5.791% | -8,42…-3,16% | -4.31 | <1% | 25 | -1923 USD, -732 EUR, -2847 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 270 | 104 / 166 | -0.222% | -0,36…-0,08% | -3.1 | <1% | 98 | -394 USD, -40 EUR, -165 PLN |
| kupno | 135 | 26 / 109 | -1.235% | -1,44…-1,03% | -11.61 | <1% | 22 | -1720 USD, -72 EUR, +124 PLN |
| opcja | 270 | 93 / 177 | -4.770% | -8,48…-1,06% | -2.52 | <1% | 88 | -9430 USD, -2358 EUR, -1093 PLN |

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
| GPW | 121 | 50 / 71 | -0.937% | -8,53…+6,66% | -0.24 | 41% | 38 | -1133 PLN |
| akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| krypto | 497 | 166 / 331 | -2.128% | -2,90…-1,35% | -5.39 | <1% | 163 | -10575 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 135 | 56 / 79 | -0.015% | -0,22…+0,19% | -0.14 | 44% | 54 | +347 USD, -43 EUR, -325 PLN |
| CFD · wzrost | 135 | 48 / 87 | -0.428% | -0,61…-0,24% | -4.52 | <1% | 44 | -741 USD, +3 EUR, +160 PLN |
| kupno · wzrost | 135 | 26 / 109 | -1.235% | -1,44…-1,03% | -11.61 | <1% | 22 | -1720 USD, -72 EUR, +124 PLN |
| opcja · spadek | 135 | 50 / 85 | -7.899% | -11,41…-4,39% | -4.42 | <1% | 49 | +1300 USD, -2154 EUR, -9810 PLN |
| opcja · wzrost | 135 | 43 / 92 | -1.642% | -8,14…+4,86% | -0.49 | 31% | 39 | -10730 USD, -203 EUR, +8717 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · krypto | 69 | 17 / 52 | -2.567% | -5,00…-0,13% | -2.07 | 2% | 17 | -1771 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.097% | -33,46…-4,74% | -2.61 | <1% | 0 | -2292 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -4.001% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 12 | 2 / 10 | -0.896% | -2,68…+0,89% | -0.99 | 16% | 2 | -108 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 26 | 21 / 5 | +11.327% | -2,24…+24,90% | 1.64 | 95% | 18 | +2945 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 96 | 36 / 60 | -1.621% | -3,03…-0,21% | -2.25 | 1% | 36 | -1556 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.719% | -11,38…+14,82% | 0.26 | 60% | 17 | +1032 PLN |
| H4 kup i sprzedaj naraz · krypto | 238 | 82 / 156 | -1.884% | -3,08…-0,69% | -3.1 | <1% | 79 | -4485 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.791% | -28,99…-6,59% | -3.11 | <1% | 0 | -2847 PLN |
| H5 powrót do średniej · krypto | 73 | 25 / 48 | -2.634% | -4,36…-0,91% | -3.0 | <1% | 25 | -1923 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 22 | 6 / 16 | +6.726% | -32,05…+45,50% | 0.34 | 63% | 3 | +1480 PLN |
| panika | 133 | 40 / 93 | -3.645% | -5,24…-2,05% | -4.49 | <1% | 39 | -2041 USD, -2470 EUR, -336 PLN |
| trend spadkowy | 501 | 175 / 326 | -1.921% | -2,90…-0,94% | -3.84 | <1% | 164 | -9126 USD, -499 PLN |
| trend wzrostowy | 19 | 2 / 17 | -11.332% | -18,35…-4,31% | -3.16 | <1% | 2 | -376 USD, -1777 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 61 | 15 / 46 | -2.414% | -5,14…+0,31% | -1.74 | 4% | 15 | -1556 USD, +83 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.708% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 28 | 6 / 22 | -7.178% | -11,49…-2,87% | -3.26 | <1% | 6 | -609 USD, -1401 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 28 | 7 / 21 | -1.658% | -3,71…+0,39% | -1.58 | 6% | 7 | -191 USD, -108 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 109 | 51 / 58 | +0.149% | -1,62…+1,91% | 0.17 | 57% | 48 | -1480 USD, +1642 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -8.825% | -16,37…-1,28% | -2.29 | 1% | 0 | -376 USD, -242 PLN |
| H4 kup i sprzedaj naraz · boczny | 11 | 3 / 8 | +17.059% | -51,18…+85,30% | 0.49 | 69% | 0 | +1876 PLN |
| H4 kup i sprzedaj naraz · panika | 65 | 24 / 41 | -3.020% | -5,31…-0,73% | -2.59 | <1% | 23 | -896 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 228 | 82 / 146 | -1.309% | -2,89…+0,27% | -1.62 | 5% | 74 | -3845 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 12 | 2 / 10 | -12.793% | -23,17…-2,42% | -2.42 | <1% | 2 | -1535 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.060% | -69,36…+11,24% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 75 | 21 / 54 | -4.427% | -6,63…-2,23% | -3.94 | <1% | 21 | -1636 USD, -1684 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 50 | 0 / 50 | -5.763% | -7,50…-4,03% | -6.5 | <1% | 0 | -2144 USD, -572 EUR, -166 PLN |
| koszty | 78 | 0 / 78 | -1.836% | -2,38…-1,29% | -6.62 | <1% | 0 | -1100 USD, -278 EUR, -55 PLN |
| stop | 312 | 0 / 312 | -9.459% | -10,82…-8,10% | -13.61 | <1% | 0 | -17028 USD, -1700 EUR, -10783 PLN |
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
| H1 przecięcie średnich | CFD | 27 | +0.354 pkt % | 1.0 | nie |
| H1 przecięcie średnich | kupno | 15 | +0.178 pkt % | 0.72 | nie |
| H1 przecięcie średnich | opcja | 27 | +4.126 pkt % | 1.04 | nie |
| H2 RSI odbicie | CFD | 13 | -0.303 pkt % | -2.41 | nie |
| H2 RSI odbicie | kupno | 7 | -0.504 pkt % | -2.54 | nie |
| H2 RSI odbicie | opcja | 13 | -7.379 pkt % | -1.84 | nie |
| H3 wybicie 20 świec | CFD | 46 | +0.144 pkt % | 0.77 | nie |
| H3 wybicie 20 świec | kupno | 22 | -0.297 pkt % | -1.57 | nie |
| H3 wybicie 20 świec | opcja | 46 | -0.096 pkt % | -0.04 | nie |
| H4 kup i sprzedaj naraz | CFD | 95 | +0.432 pkt % | 2.84 | tak |
| H4 kup i sprzedaj naraz | kupno | 51 | +0.191 pkt % | 1.02 | nie |
| H4 kup i sprzedaj naraz | opcja | 95 | +5.287 pkt % | 3.01 | tak |
| H5 powrót do średniej | CFD | 32 | +0.255 pkt % | 1.04 | nie |
| H5 powrót do średniej | kupno | 16 | -0.230 pkt % | -0.64 | nie |
| H5 powrót do średniej | opcja | 32 | +2.266 pkt % | 0.89 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48225.4102 | -3.48% (-35 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48225.4102 | -3.67% (-37 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48225.4102 | +2.89% (+29 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1545.4 | -2.86% (-29 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1545.4 | -3.05% (-30 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1545.4 | +2.27% (+23 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.42 | -3.27% (-33 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.42 | -3.46% (-35 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.42 | +2.68% (+27 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7518 | -8.32% (-83 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7518 | -8.50% (-85 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7518 | +7.73% (+77 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 459.2 | -1.96% (-20 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 459.2 | -2.15% (-22 USD) |
| BNB-USD | CFD | spadek | 467.44 | 459.2 | +1.37% (+14 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0461 | -8.44% (-84 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0461 | -8.63% (-86 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0461 | +7.85% (+78 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 172.16 | +0.44% (+4 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.16 | +0.51% (+5 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.16 | -0.77% (-8 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.64 | +0.25% (+3 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.64 | +0.32% (+3 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.64 | -0.58% (-6 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 751.66 | +0.21% (+2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 751.66 | +0.28% (+3 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 751.66 | -0.54% (-5 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 109.22 | +3.62% (+36 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 109.22 | +3.79% (+38 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 109.22 | -4.25% (-42 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.96 | +5.75% (+57 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.96 | +5.92% (+59 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.96 | -6.38% (-64 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.2 | +1.97% (+20 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.2 | +2.14% (+21 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.2 | -2.60% (-26 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.85 | +2.08% (+21 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.85 | +2.25% (+22 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.85 | -2.71% (-27 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 307.9 | -0.88% (-9 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 307.9 | -0.72% (-7 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 307.9 | +0.25% (+3 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.83 | -1.16% (-12 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.83 | -0.99% (-10 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.83 | +0.53% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32760.0 | +0.59% (+6 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32760.0 | +0.76% (+8 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32760.0 | -1.22% (-12 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.2 | +1.90% (+19 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.2 | +2.07% (+21 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.2 | -2.53% (-25 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.14 | +2.53% (+25 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.14 | +2.70% (+27 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.14 | -3.16% (-32 PLN) |
- Suma długich w USD: -333
- Suma długich w EUR: +1
- Suma długich w PLN: +122

To nie jest porada inwestycyjna.