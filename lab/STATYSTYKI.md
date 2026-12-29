# Laboratorium na papierze: stan na 2026-12-29 11:28 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 602, na zysk: 191, na stratę: 411; pozycji, które były na minusie i zamknęły się na plusie: 176.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 70 | 20 / 50 | -2.345% | -4,93…+0,24% | -1.78 | 4% | 20 | -1724 USD, +83 PLN |
| H2 RSI odbicie | 35 | 6 / 29 | -9.715% | -15,58…-3,85% | -3.25 | <1% | 6 | -840 USD, -567 EUR, -1994 PLN |
| H3 wybicie 20 świec | 129 | 49 / 80 | +0.122% | -2,82…+3,06% | 0.08 | 53% | 46 | -2166 USD, -171 EUR, +2495 PLN |
| H4 kup i sprzedaj naraz | 281 | 93 / 188 | -1.485% | -4,41…+1,44% | -0.99 | 16% | 81 | -5086 USD, -567 EUR, +1480 PLN |
| H5 powrót do średniej | 85 | 23 / 62 | -5.436% | -8,21…-2,66% | -3.84 | <1% | 23 | -2036 USD, -567 EUR, -2018 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 239 | 89 / 150 | -0.256% | -0,41…-0,10% | -3.31 | <1% | 83 | -448 USD, -38 EUR, -126 PLN |
| kupno | 124 | 22 / 102 | -1.306% | -1,52…-1,09% | -11.98 | <1% | 18 | -1667 USD, -35 EUR, +83 PLN |
| opcja | 239 | 80 / 159 | -4.812% | -8,89…-0,73% | -2.31 | 1% | 75 | -9737 USD, -1799 EUR, +34 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 102 | 32 / 70 | -0.586% | -0,78…-0,39% | -5.87 | <1% | 10 | -598 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 21 | 0 / 21 | -8.913% | -14,17…-3,65% | -3.32 | <1% | 0 | -1872 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 91 | 36 / 55 | -0.009% | -9,85…+9,83% | -0.0 | 50% | 24 | -8 PLN |
| akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| krypto | 472 | 153 / 319 | -2.306% | -3,11…-1,50% | -5.64 | <1% | 150 | -10882 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 115 | 48 / 67 | -0.004% | -0,23…+0,23% | -0.03 | 49% | 46 | +268 USD, -36 EUR, -237 PLN |
| CFD · wzrost | 124 | 41 / 83 | -0.489% | -0,68…-0,30% | -4.97 | <1% | 37 | -716 USD, -2 EUR, +111 PLN |
| kupno · wzrost | 124 | 22 / 102 | -1.306% | -1,52…-1,09% | -11.98 | <1% | 18 | -1667 USD, -35 EUR, +83 PLN |
| opcja · spadek | 115 | 43 / 72 | -7.384% | -11,27…-3,50% | -3.72 | <1% | 42 | +644 USD, -1665 EUR, -7471 PLN |
| opcja · wzrost | 124 | 37 / 87 | -2.428% | -9,41…+4,55% | -0.68 | 25% | 33 | -10381 USD, -134 EUR, +7505 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · krypto | 63 | 17 / 46 | -2.385% | -5,01…+0,24% | -1.78 | 4% | 17 | -1503 USD |
| H2 RSI odbicie · ETF Europa | 4 | 0 / 4 | -14.171% | -29,54…+1,19% | -1.81 | 4% | 0 | -567 EUR |
| H2 RSI odbicie · GPW | 10 | 0 / 10 | -19.936% | -36,81…-3,06% | -2.32 | 1% | 0 | -1994 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -3.999% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.902% | -3,35…-0,46% | -2.58 | <1% | 0 | -171 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 18 | 15 / 3 | +13.864% | -4,90…+32,63% | 1.45 | 93% | 12 | +2495 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| H3 wybicie 20 świec · krypto | 89 | 32 / 57 | -1.881% | -3,33…-0,43% | -2.55 | <1% | 32 | -1674 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 4 | 0 / 4 | -14.171% | -29,54…+1,19% | -1.81 | 4% | 0 | -567 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 46 | 18 / 28 | +3.216% | -13,58…+20,01% | 0.38 | 65% | 9 | +1480 PLN |
| H4 kup i sprzedaj naraz · krypto | 228 | 75 / 153 | -2.118% | -3,35…-0,89% | -3.37 | <1% | 72 | -4830 USD |
| H5 powrót do średniej · ETF Europa | 4 | 0 / 4 | -14.171% | -29,54…+1,19% | -1.81 | 4% | 0 | -567 EUR |
| H5 powrót do średniej · GPW | 10 | 0 / 10 | -20.181% | -37,10…-3,26% | -2.34 | <1% | 0 | -2018 PLN |
| H5 powrót do średniej · krypto | 71 | 23 / 48 | -2.868% | -4,60…-1,13% | -3.24 | <1% | 23 | -2036 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 18 | 6 / 12 | +11.770% | -35,41…+58,95% | 0.49 | 69% | 3 | +2119 PLN |
| panika | 110 | 30 / 80 | -3.964% | -5,76…-2,16% | -4.32 | <1% | 29 | -2087 USD, -1872 EUR, -401 PLN |
| trend spadkowy | 461 | 155 / 306 | -2.150% | -3,14…-1,16% | -4.26 | <1% | 144 | -9388 USD, -522 PLN |
| trend wzrostowy | 13 | 0 / 13 | -12.159% | -20,77…-3,55% | -2.77 | <1% | 0 | -377 USD, -1203 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.910% | -8,14…+2,32% | -1.09 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 55 | 15 / 40 | -2.190% | -5,17…+0,79% | -1.44 | 7% | 15 | -1288 USD, +83 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 7 | 0 / 7 | -11.395% | -20,96…-1,83% | -2.34 | <1% | 0 | -231 USD, -567 EUR |
| H2 RSI odbicie · trend spadkowy | 26 | 6 / 20 | -6.584% | -10,90…-2,26% | -2.99 | <1% | 6 | -609 USD, -1103 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 25 | 5 / 20 | -2.093% | -4,26…+0,07% | -1.89 | 3% | 5 | -186 USD, -171 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 96 | 41 / 55 | -0.680% | -2,35…+0,99% | -0.8 | 21% | 38 | -1603 USD, +950 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.545% | -15,81…+0,72% | -1.79 | 4% | 0 | -377 USD |
| H4 kup i sprzedaj naraz · boczny | 9 | 3 / 6 | +24.930% | -58,24…+108,10% | 0.59 | 72% | 0 | +2244 PLN |
| H4 kup i sprzedaj naraz · panika | 49 | 16 / 33 | -3.567% | -6,36…-0,78% | -2.51 | <1% | 15 | -945 USD, -567 EUR, -235 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 215 | 74 / 141 | -1.612% | -3,21…-0,01% | -1.98 | 2% | 66 | -4140 USD, +675 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 8 | 0 / 8 | -15.043% | -28,09…-1,99% | -2.26 | 1% | 0 | -1203 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 14 | 4 / 10 | -6.107% | -11,85…-0,36% | -2.08 | 2% | 4 | -288 USD, -567 EUR |
| H5 powrót do średniej · trend spadkowy | 69 | 19 / 50 | -4.167% | -6,34…-2,00% | -3.76 | <1% | 19 | -1748 USD, -1127 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 42 | 0 / 42 | -5.408% | -7,20…-3,61% | -5.9 | <1% | 0 | -2031 USD, -75 EUR, -166 PLN |
| koszty | 68 | 0 / 68 | -1.714% | -2,28…-1,15% | -5.95 | <1% | 0 | -1015 USD, -96 EUR, -55 PLN |
| stop | 289 | 0 / 289 | -9.242% | -10,64…-7,84% | -12.92 | <1% | 0 | -16703 USD, -1700 EUR, -8306 PLN |
| sygnał | 12 | 0 / 12 | -6.756% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 24 | +0.344 pkt % | 0.86 | nie |
| H1 przecięcie średnich | kupno | 12 | +0.109 pkt % | 0.33 | nie |
| H1 przecięcie średnich | opcja | 24 | +3.927 pkt % | 0.88 | nie |
| H2 RSI odbicie | CFD | 11 | -0.337 pkt % | -2.37 | nie |
| H2 RSI odbicie | kupno | 6 | -0.546 pkt % | -2.37 | nie |
| H2 RSI odbicie | opcja | 11 | -3.921 pkt % | -2.72 | nie |
| H3 wybicie 20 świec | CFD | 37 | +0.128 pkt % | 0.64 | nie |
| H3 wybicie 20 świec | kupno | 17 | -0.172 pkt % | -0.81 | nie |
| H3 wybicie 20 świec | opcja | 37 | +0.564 pkt % | 0.25 | nie |
| H4 kup i sprzedaj naraz | CFD | 94 | +0.419 pkt % | 2.74 | tak |
| H4 kup i sprzedaj naraz | kupno | 54 | +0.171 pkt % | 0.94 | nie |
| H4 kup i sprzedaj naraz | opcja | 94 | +5.330 pkt % | 3.29 | tak |
| H5 powrót do średniej | CFD | 28 | +0.207 pkt % | 0.79 | nie |
| H5 powrót do średniej | kupno | 16 | -0.295 pkt % | -0.86 | nie |
| H5 powrót do średniej | opcja | 28 | +1.733 pkt % | 0.64 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 48266.6992 | -3.40% (-34 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48266.6992 | -3.59% (-36 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48266.6992 | +2.82% (+28 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1546.96 | -2.77% (-28 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1546.96 | -2.96% (-30 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1546.96 | +2.19% (+22 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.39 | -3.32% (-33 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.39 | -3.50% (-35 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.39 | +2.73% (+27 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7534 | -8.13% (-81 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7534 | -8.32% (-83 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7534 | +7.55% (+75 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 459.3 | -1.88% (-19 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 459.3 | -2.07% (-21 USD) |
| BNB-USD | CFD | spadek | 467.17 | 459.3 | +1.30% (+13 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0463 | -8.06% (-81 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0463 | -8.25% (-82 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0463 | +7.48% (+75 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.76 | -1.00% (-10 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.76 | -1.01% (-10 USD) |
| AAPL | CFD | spadek | 346.89 | 343.76 | +0.80% (+8 USD) |
| MSFT | kupno | wzrost | 465.9225 | 463.73 | -0.57% (-6 USD) |
| MSFT | CFD | wzrost | 465.9225 | 463.73 | -0.58% (-6 USD) |
| MSFT | CFD | spadek | 465.9225 | 463.73 | +0.36% (+4 USD) |
| NVDA | kupno | wzrost | 138.655 | 141.85 | +2.20% (+22 USD) |
| NVDA | CFD | wzrost | 138.655 | 141.85 | +2.20% (+22 USD) |
| NVDA | CFD | spadek | 138.655 | 141.85 | -2.41% (-24 USD) |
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
| XOM | kupno | wzrost | 161.56 | 161.4 | -0.20% (-2 USD) |
| XOM | CFD | wzrost | 161.56 | 161.4 | -0.21% (-2 USD) |
| XOM | CFD | spadek | 161.56 | 161.4 | -0.01% (-0 USD) |
| SPY | kupno | wzrost | 736.57 | 738.58 | +0.17% (+2 USD) |
| SPY | CFD | wzrost | 736.57 | 738.58 | +0.21% (+2 USD) |
| SPY | CFD | spadek | 736.57 | 738.58 | -0.34% (-3 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 171.96 | +0.33% (+3 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.96 | +0.40% (+4 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.96 | -0.65% (-7 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.48 | +0.13% (+1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.48 | +0.20% (+2 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.48 | -0.46% (-5 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 750.6 | +0.07% (+1 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 750.6 | +0.15% (+1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 750.6 | -0.40% (-4 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.98 | +3.39% (+34 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.98 | +3.56% (+36 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.98 | -4.02% (-40 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.52 | +5.40% (+54 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.52 | +5.57% (+56 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.52 | -6.02% (-60 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.14 | +1.88% (+19 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.14 | +2.05% (+21 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.14 | -2.51% (-25 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 243.0 | +2.57% (+26 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 243.0 | +2.74% (+27 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 243.0 | -3.19% (-32 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.1 | -1.47% (-15 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.1 | -1.29% (-13 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.1 | +0.84% (+8 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.38 | -1.75% (-18 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.38 | -1.58% (-16 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.38 | +1.13% (+11 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32540.0 | -0.09% (-1 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32540.0 | +0.08% (+1 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32540.0 | -0.54% (-5 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.1 | +1.64% (+16 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.1 | +1.81% (+18 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.1 | -2.26% (-23 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.83 | +2.17% (+22 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.83 | +2.34% (+23 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.83 | -2.80% (-28 PLN) |
- Suma długich w USD: -332
- Suma długich w EUR: -2
- Suma długich w PLN: +96

To nie jest porada inwestycyjna.