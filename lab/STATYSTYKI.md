# Laboratorium na papierze: stan na 2026-12-29 15:25 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 684, na zysk: 230, na stratę: 454; pozycji, które były na minusie i zamknęły się na plusie: 215.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 75 | 20 / 55 | -2.604% | -5,05…-0,15% | -2.08 | 2% | 20 | -2036 USD, +83 PLN |
| H2 RSI odbicie | 39 | 6 / 33 | -9.905% | -15,29…-4,52% | -3.6 | <1% | 6 | -840 USD, -732 EUR, -2291 PLN |
| H3 wybicie 20 świec | 159 | 70 / 89 | +1.172% | -1,43…+3,77% | 0.88 | 81% | 67 | -1985 USD, -235 EUR, +4083 PLN |
| H4 kup i sprzedaj naraz | 316 | 111 / 205 | -1.503% | -4,15…+1,15% | -1.11 | 13% | 99 | -4882 USD, -897 EUR, +1028 PLN |
| H5 powrót do średniej | 93 | 23 / 70 | -6.036% | -8,70…-3,37% | -4.44 | <1% | 23 | -2036 USD, -732 EUR, -2844 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 273 | 106 / 167 | -0.218% | -0,36…-0,08% | -3.07 | <1% | 100 | -416 USD, -42 EUR, -137 PLN |
| kupno | 138 | 29 / 109 | -1.186% | -1,40…-0,98% | -11.11 | <1% | 25 | -1688 USD, -96 EUR, +147 PLN |
| opcja | 273 | 95 / 178 | -4.447% | -8,14…-0,75% | -2.36 | <1% | 90 | -9675 USD, -2460 EUR, -6 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 103 | 32 / 71 | -0.591% | -0,79…-0,40% | -5.97 | <1% | 10 | -609 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.771% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 130 | 59 / 71 | +0.003% | -7,13…+7,14% | 0.0 | 50% | 47 | +5 PLN |
| akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| krypto | 491 | 164 / 327 | -2.201% | -2,98…-1,42% | -5.53 | <1% | 161 | -10809 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 135 | 55 / 80 | -0.041% | -0,25…+0,16% | -0.4 | 34% | 53 | +312 USD, -43 EUR, -325 PLN |
| CFD · wzrost | 138 | 51 / 87 | -0.390% | -0,57…-0,20% | -4.14 | <1% | 47 | -728 USD, +2 EUR, +188 PLN |
| kupno · wzrost | 138 | 29 / 109 | -1.186% | -1,40…-0,98% | -11.11 | <1% | 25 | -1688 USD, -96 EUR, +147 PLN |
| opcja · spadek | 135 | 49 / 86 | -8.209% | -11,70…-4,72% | -4.61 | <1% | 48 | +882 USD, -2154 EUR, -9810 PLN |
| opcja · wzrost | 138 | 46 / 92 | -0.766% | -7,19…+5,66% | -0.23 | 41% | 42 | -10557 USD, -305 EUR, +9805 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · krypto | 68 | 17 / 51 | -2.668% | -5,15…-0,19% | -2.11 | 2% | 17 | -1815 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.089% | -33,45…-4,73% | -2.61 | <1% | 0 | -2291 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -3.999% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 35 | 30 / 5 | +11.666% | +1,24…+22,10% | 2.19 | 99% | 27 | +4083 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| H3 wybicie 20 świec · krypto | 93 | 36 / 57 | -1.604% | -3,02…-0,19% | -2.22 | 1% | 36 | -1492 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +1.714% | -11,39…+14,82% | 0.26 | 60% | 17 | +1028 PLN |
| H4 kup i sprzedaj naraz · krypto | 238 | 82 / 156 | -1.944% | -3,14…-0,75% | -3.19 | <1% | 79 | -4626 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.778% | -28,97…-6,58% | -3.11 | <1% | 0 | -2844 PLN |
| H5 powrót do średniej · krypto | 71 | 23 / 48 | -2.868% | -4,60…-1,14% | -3.24 | <1% | 23 | -2036 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 28 | 12 / 16 | +8.100% | -22,39…+38,59% | 0.52 | 70% | 9 | +2268 PLN |
| panika | 139 | 40 / 99 | -3.577% | -5,10…-2,06% | -4.61 | <1% | 39 | -2038 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 498 | 176 / 322 | -1.910% | -2,91…-0,92% | -3.76 | <1% | 165 | -9364 USD, -150 PLN |
| trend wzrostowy | 19 | 2 / 17 | -11.339% | -18,36…-4,32% | -3.16 | <1% | 2 | -377 USD, -1777 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.910% | -8,14…+2,32% | -1.09 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 60 | 15 / 45 | -2.528% | -5,32…+0,26% | -1.78 | 4% | 15 | -1600 USD, +83 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.703% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 28 | 6 / 22 | -7.175% | -11,48…-2,87% | -3.27 | <1% | 6 | -609 USD, -1400 PLN |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +27.809% | -8,70…+64,31% | 1.49 | 93% | 9 | +2503 PLN |
| H3 wybicie 20 świec · panika | 34 | 7 / 27 | -1.726% | -3,43…-0,03% | -1.99 | 2% | 7 | -186 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 109 | 54 / 55 | +0.520% | -1,31…+2,35% | 0.56 | 71% | 51 | -1421 USD, +1988 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -8.847% | -16,41…-1,28% | -2.29 | 1% | 0 | -377 USD, -242 PLN |
| H4 kup i sprzedaj naraz · boczny | 11 | 3 / 8 | +17.017% | -51,23…+85,27% | 0.49 | 69% | 0 | +1872 PLN |
| H4 kup i sprzedaj naraz · panika | 65 | 24 / 41 | -3.022% | -5,30…-0,74% | -2.6 | <1% | 23 | -896 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 228 | 82 / 146 | -1.370% | -2,96…+0,22% | -1.69 | 5% | 74 | -3985 USD, +862 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 12 | 2 / 10 | -12.793% | -23,17…-2,42% | -2.42 | <1% | 2 | -1535 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.032% | -69,34…+11,27% | -1.41 | 8% | 0 | -1161 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 73 | 19 / 54 | -4.701% | -6,92…-2,48% | -4.15 | <1% | 19 | -1748 USD, -1683 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 51 | 0 / 51 | -5.568% | -7,27…-3,86% | -6.4 | <1% | 0 | -2031 USD, -643 EUR, -166 PLN |
| koszty | 81 | 0 / 81 | -1.843% | -2,37…-1,31% | -6.83 | <1% | 0 | -1105 USD, -334 EUR, -55 PLN |
| stop | 308 | 0 / 308 | -9.544% | -10,92…-8,17% | -13.57 | <1% | 0 | -16912 USD, -1700 EUR, -10783 PLN |
| sygnał | 14 | 0 / 14 | -6.520% | -10,14…-2,90% | -3.53 | <1% | 0 | -720 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 27 | +0.212 pkt % | 0.56 | nie |
| H1 przecięcie średnich | kupno | 14 | +0.124 pkt % | 0.45 | nie |
| H1 przecięcie średnich | opcja | 27 | +2.695 pkt % | 0.65 | nie |
| H2 RSI odbicie | CFD | 15 | -0.248 pkt % | -2.21 | nie |
| H2 RSI odbicie | kupno | 7 | -0.507 pkt % | -2.55 | nie |
| H2 RSI odbicie | opcja | 15 | -2.901 pkt % | -2.02 | nie |
| H3 wybicie 20 świec | CFD | 49 | +0.145 pkt % | 0.91 | nie |
| H3 wybicie 20 świec | kupno | 26 | -0.159 pkt % | -1.02 | nie |
| H3 wybicie 20 świec | opcja | 49 | +0.957 pkt % | 0.52 | nie |
| H4 kup i sprzedaj naraz | CFD | 99 | +0.404 pkt % | 2.83 | tak |
| H4 kup i sprzedaj naraz | kupno | 52 | +0.195 pkt % | 1.06 | nie |
| H4 kup i sprzedaj naraz | opcja | 99 | +5.548 pkt % | 3.43 | tak |
| H5 powrót do średniej | CFD | 31 | +0.215 pkt % | 0.89 | nie |
| H5 powrót do średniej | kupno | 15 | -0.293 pkt % | -0.77 | nie |
| H5 powrót do średniej | opcja | 31 | +2.493 pkt % | 1.0 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 48321.0117 | -3.29% (-33 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48321.0117 | -3.48% (-35 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48321.0117 | +2.71% (+27 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1549.76 | -2.60% (-26 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1549.76 | -2.79% (-28 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1549.76 | +2.01% (+20 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.72 | -2.78% (-28 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.72 | -2.97% (-30 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.72 | +2.19% (+22 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7539 | -8.07% (-81 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7539 | -8.26% (-83 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7539 | +7.48% (+75 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 459.91 | -1.75% (-18 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 459.91 | -1.94% (-19 USD) |
| BNB-USD | CFD | spadek | 467.17 | 459.91 | +1.16% (+12 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0463 | -7.96% (-80 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0463 | -8.15% (-82 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0463 | +7.37% (+74 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.77 | -1.00% (-10 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.77 | -1.01% (-10 USD) |
| AAPL | CFD | spadek | 346.89 | 343.77 | +0.79% (+8 USD) |
| MSFT | kupno | wzrost | 465.9225 | 463.67 | -0.58% (-6 USD) |
| MSFT | CFD | wzrost | 465.9225 | 463.67 | -0.59% (-6 USD) |
| MSFT | CFD | spadek | 465.9225 | 463.67 | +0.38% (+4 USD) |
| NVDA | kupno | wzrost | 138.655 | 141.87 | +2.22% (+22 USD) |
| NVDA | CFD | wzrost | 138.655 | 141.87 | +2.21% (+22 USD) |
| NVDA | CFD | spadek | 138.655 | 141.87 | -2.42% (-24 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.98 | +0.56% (+6 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.98 | +0.56% (+6 USD) |
| AMZN | CFD | spadek | 272.18 | 273.98 | -0.77% (-8 USD) |
| TSLA | kupno | wzrost | 388.907 | 385.73 | -0.92% (-9 USD) |
| TSLA | CFD | wzrost | 388.907 | 385.73 | -0.92% (-9 USD) |
| TSLA | CFD | spadek | 388.907 | 385.73 | +0.71% (+7 USD) |
| META | kupno | wzrost | 726.67 | 729.09 | +0.23% (+2 USD) |
| META | CFD | wzrost | 726.67 | 729.09 | +0.23% (+2 USD) |
| META | CFD | spadek | 726.67 | 729.09 | -0.44% (-4 USD) |
| JPM | kupno | wzrost | 310.37 | 311.475 | +0.26% (+3 USD) |
| JPM | CFD | wzrost | 310.37 | 311.475 | +0.25% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.475 | -0.46% (-5 USD) |
| XOM | kupno | wzrost | 161.56 | 161.4 | -0.20% (-2 USD) |
| XOM | CFD | wzrost | 161.56 | 161.4 | -0.21% (-2 USD) |
| XOM | CFD | spadek | 161.56 | 161.4 | -0.01% (-0 USD) |
| SPY | kupno | wzrost | 736.57 | 738.65 | +0.18% (+2 USD) |
| SPY | CFD | wzrost | 736.57 | 738.65 | +0.22% (+2 USD) |
| SPY | CFD | spadek | 736.57 | 738.65 | -0.35% (-3 USD) |
| QQQ | kupno | wzrost | 676.042 | 678.7 | +0.29% (+3 USD) |
| QQQ | CFD | wzrost | 676.042 | 678.7 | +0.33% (+3 USD) |
| QQQ | CFD | spadek | 676.042 | 678.7 | -0.46% (-5 USD) |
| IWM | kupno | wzrost | 267.23 | 267.22 | -0.10% (-1 USD) |
| IWM | CFD | wzrost | 267.23 | 267.22 | -0.07% (-1 USD) |
| IWM | CFD | spadek | 267.23 | 267.22 | -0.06% (-1 USD) |
| GLD | kupno | wzrost | 328.95 | 329.06 | -0.07% (-1 USD) |
| GLD | CFD | wzrost | 328.95 | 329.06 | -0.03% (-0 USD) |
| GLD | CFD | spadek | 328.95 | 329.06 | -0.10% (-1 USD) |
| TLT | kupno | wzrost | 79.748 | 79.69 | -0.17% (-2 USD) |
| TLT | CFD | wzrost | 79.748 | 79.69 | -0.14% (-1 USD) |
| TLT | CFD | spadek | 79.748 | 79.69 | +0.01% (+0 USD) |
| EEM | kupno | wzrost | 56.26 | 56.76 | +0.79% (+8 USD) |
| EEM | CFD | wzrost | 56.26 | 56.76 | +0.82% (+8 USD) |
| EEM | CFD | spadek | 56.26 | 56.76 | -0.95% (-10 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 172.12 | +0.42% (+4 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.12 | +0.49% (+5 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.12 | -0.75% (-8 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.67 | +0.27% (+3 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.67 | +0.34% (+3 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.67 | -0.60% (-6 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 751.7 | +0.22% (+2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 751.7 | +0.29% (+3 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 751.7 | -0.55% (-6 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 109.12 | +3.52% (+35 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 109.12 | +3.69% (+37 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 109.12 | -4.16% (-42 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 133.22 | +5.95% (+60 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 133.22 | +6.12% (+61 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 133.22 | -6.59% (-66 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.28 | +2.09% (+21 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.28 | +2.25% (+23 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.28 | -2.72% (-27 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.9 | +2.10% (+21 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.9 | +2.27% (+23 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.9 | -2.73% (-27 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 308.0 | -0.85% (-9 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 308.0 | -0.68% (-7 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 308.0 | +0.22% (+2 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.86 | -1.12% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.86 | -0.95% (-9 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.86 | +0.48% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32660.0 | +0.28% (+3 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32660.0 | +0.45% (+4 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32660.0 | -0.91% (-9 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.1 | +1.64% (+16 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.1 | +1.80% (+18 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.1 | -2.27% (-23 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.15 | +2.54% (+25 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.15 | +2.71% (+27 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.15 | -3.17% (-32 PLN) |
- Suma długich w USD: -321
- Suma długich w EUR: +1
- Suma długich w PLN: +120

To nie jest porada inwestycyjna.