# Laboratorium na papierze: stan na 2026-12-29 09:38 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 591, na zysk: 187, na stratę: 404; pozycji, które były na minusie i zamknęły się na plusie: 172.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 70 | 20 / 50 | -2.071% | -4,59…+0,45% | -1.61 | 5% | 20 | -1533 USD, +83 PLN |
| H2 RSI odbicie | 33 | 6 / 27 | -9.528% | -15,66…-3,39% | -3.04 | <1% | 6 | -840 USD, -567 EUR, -1737 PLN |
| H3 wybicie 20 świec | 132 | 49 / 83 | +0.072% | -2,81…+2,96% | 0.05 | 52% | 46 | -2229 USD, -171 EUR, +2495 PLN |
| H4 kup i sprzedaj naraz | 271 | 91 / 180 | -1.191% | -4,20…+1,82% | -0.78 | 22% | 79 | -5175 USD, -567 EUR, +2516 PLN |
| H5 powrót do średniej | 83 | 21 / 62 | -5.498% | -8,35…-2,65% | -3.78 | <1% | 21 | -1978 USD, -567 EUR, -2018 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 233 | 87 / 146 | -0.240% | -0,39…-0,09% | -3.06 | <1% | 81 | -450 USD, -38 EUR, -70 PLN |
| kupno | 125 | 22 / 103 | -1.301% | -1,51…-1,09% | -12.05 | <1% | 18 | -1674 USD, -35 EUR, +83 PLN |
| opcja | 233 | 78 / 155 | -4.360% | -8,52…-0,20% | -2.05 | 2% | 73 | -9631 USD, -1799 EUR, +1272 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 103 | 32 / 71 | -0.577% | -0,77…-0,38% | -5.84 | <1% | 10 | -595 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 21 | 0 / 21 | -8.913% | -14,17…-3,65% | -3.32 | <1% | 0 | -1872 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 81 | 36 / 45 | +1.586% | -9,39…+12,56% | 0.28 | 61% | 24 | +1284 PLN |
| akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| krypto | 471 | 149 / 322 | -2.290% | -3,09…-1,49% | -5.64 | <1% | 146 | -10787 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 108 | 46 / 62 | +0.042% | -0,19…+0,28% | 0.35 | 64% | 44 | +263 USD, -36 EUR, -181 PLN |
| CFD · wzrost | 125 | 41 / 84 | -0.484% | -0,68…-0,29% | -4.96 | <1% | 37 | -713 USD, -2 EUR, +111 PLN |
| kupno · wzrost | 125 | 22 / 103 | -1.301% | -1,51…-1,09% | -12.05 | <1% | 18 | -1674 USD, -35 EUR, +83 PLN |
| opcja · spadek | 108 | 41 / 67 | -6.653% | -10,71…-2,60% | -3.21 | <1% | 40 | +713 USD, -1665 EUR, -6233 PLN |
| opcja · wzrost | 125 | 37 / 88 | -2.379% | -9,30…+4,54% | -0.67 | 25% | 33 | -10344 USD, -134 EUR, +7505 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · krypto | 63 | 17 / 46 | -2.081% | -4,64…+0,48% | -1.6 | 5% | 17 | -1311 USD |
| H2 RSI odbicie · ETF Europa | 4 | 0 / 4 | -14.171% | -29,54…+1,19% | -1.81 | 4% | 0 | -567 EUR |
| H2 RSI odbicie · GPW | 8 | 0 / 8 | -21.715% | -42,46…-0,97% | -2.05 | 2% | 0 | -1737 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -4.001% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.902% | -3,35…-0,46% | -2.58 | <1% | 0 | -171 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 18 | 15 / 3 | +13.864% | -4,90…+32,63% | 1.45 | 93% | 12 | +2495 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 92 | 32 / 60 | -1.889% | -3,33…-0,45% | -2.58 | <1% | 32 | -1738 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 4 | 0 / 4 | -14.171% | -29,54…+1,19% | -1.81 | 4% | 0 | -567 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 38 | 18 / 20 | +6.621% | -13,51…+26,75% | 0.64 | 74% | 9 | +2516 PLN |
| H4 kup i sprzedaj naraz · krypto | 226 | 73 / 153 | -2.177% | -3,40…-0,95% | -3.48 | <1% | 70 | -4919 USD |
| H5 powrót do średniej · ETF Europa | 4 | 0 / 4 | -14.171% | -29,54…+1,19% | -1.81 | 4% | 0 | -567 EUR |
| H5 powrót do średniej · GPW | 10 | 0 / 10 | -20.181% | -37,10…-3,26% | -2.34 | <1% | 0 | -2018 PLN |
| H5 powrót do średniej · krypto | 69 | 21 / 48 | -2.867% | -4,67…-1,06% | -3.11 | <1% | 21 | -1978 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 14 | 6 / 8 | +19.021% | -41,47…+79,51% | 0.62 | 73% | 3 | +2663 PLN |
| panika | 108 | 30 / 78 | -3.822% | -5,63…-2,01% | -4.14 | <1% | 29 | -2090 USD, -1872 EUR, -166 PLN |
| trend spadkowy | 456 | 151 / 305 | -2.039% | -3,02…-1,05% | -4.06 | <1% | 140 | -9290 USD, -9 PLN |
| trend wzrostowy | 13 | 0 / 13 | -12.147% | -20,75…-3,54% | -2.77 | <1% | 0 | -376 USD, -1203 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 55 | 15 / 40 | -1.841% | -4,74…+1,05% | -1.25 | 11% | 15 | -1096 USD, +83 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 7 | 0 / 7 | -11.401% | -20,96…-1,84% | -2.34 | <1% | 0 | -231 USD, -567 EUR |
| H2 RSI odbicie · trend spadkowy | 24 | 6 / 18 | -6.064% | -10,48…-1,65% | -2.69 | <1% | 6 | -609 USD, -846 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 25 | 5 / 20 | -2.112% | -4,30…+0,07% | -1.89 | 3% | 5 | -191 USD, -171 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 99 | 41 / 58 | -0.719% | -2,37…+0,93% | -0.85 | 20% | 38 | -1663 USD, +950 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.513% | -15,73…+0,71% | -1.79 | 4% | 0 | -376 USD |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 47 | 16 / 31 | -3.216% | -6,03…-0,40% | -2.24 | 1% | 15 | -944 USD, -567 EUR |
| H4 kup i sprzedaj naraz · trend spadkowy | 211 | 72 / 139 | -1.564% | -3,16…+0,03% | -1.92 | 3% | 64 | -4231 USD, +931 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 8 | 0 / 8 | -15.043% | -28,09…-1,99% | -2.26 | 1% | 0 | -1203 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 14 | 4 / 10 | -6.095% | -11,85…-0,34% | -2.08 | 2% | 4 | -287 USD, -567 EUR |
| H5 powrót do średniej · trend spadkowy | 67 | 17 / 50 | -4.208% | -6,46…-1,96% | -3.66 | <1% | 17 | -1692 USD, -1127 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 44 | 0 / 44 | -5.420% | -7,16…-3,68% | -6.1 | <1% | 0 | -2144 USD, -75 EUR, -166 PLN |
| koszty | 68 | 0 / 68 | -1.707% | -2,27…-1,14% | -5.94 | <1% | 0 | -1010 USD, -96 EUR, -55 PLN |
| stop | 280 | 0 / 280 | -9.029% | -10,45…-7,61% | -12.49 | <1% | 0 | -16569 USD, -1700 EUR, -7013 PLN |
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
| H1 przecięcie średnich | CFD | 24 | +0.483 pkt % | 1.26 | nie |
| H1 przecięcie średnich | kupno | 13 | +0.196 pkt % | 0.68 | nie |
| H1 przecięcie średnich | opcja | 24 | +6.129 pkt % | 1.47 | nie |
| H2 RSI odbicie | CFD | 10 | -0.225 pkt % | -3.22 | nie |
| H2 RSI odbicie | kupno | 5 | -0.332 pkt % | -2.85 | nie |
| H2 RSI odbicie | opcja | 10 | -3.450 pkt % | -3.61 | nie |
| H3 wybicie 20 świec | CFD | 40 | +0.181 pkt % | 0.9 | nie |
| H3 wybicie 20 świec | kupno | 19 | -0.166 pkt % | -0.83 | nie |
| H3 wybicie 20 świec | opcja | 40 | +1.138 pkt % | 0.51 | nie |
| H4 kup i sprzedaj naraz | CFD | 88 | +0.424 pkt % | 2.68 | tak |
| H4 kup i sprzedaj naraz | kupno | 52 | +0.205 pkt % | 1.1 | nie |
| H4 kup i sprzedaj naraz | opcja | 88 | +5.196 pkt % | 3.06 | tak |
| H5 powrót do średniej | CFD | 29 | +0.207 pkt % | 0.81 | nie |
| H5 powrót do średniej | kupno | 17 | -0.259 pkt % | -0.8 | nie |
| H5 powrót do średniej | opcja | 29 | +1.953 pkt % | 0.74 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48639.4297 | -2.65% (-26 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48639.4297 | -2.83% (-28 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48639.4297 | +2.07% (+21 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1559.2 | -1.99% (-20 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1559.2 | -2.18% (-22 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1559.2 | +1.41% (+14 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.85 | -2.57% (-26 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.85 | -2.75% (-27 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.85 | +1.98% (+20 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7616 | -7.12% (-71 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7616 | -7.30% (-73 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7616 | +6.53% (+65 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 461.9 | -1.39% (-14 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 461.9 | -1.57% (-16 USD) |
| BNB-USD | CFD | spadek | 467.44 | 461.9 | +0.80% (+8 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.047 | -6.73% (-67 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.047 | -6.91% (-69 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.047 | +6.14% (+61 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 172.2 | +0.47% (+5 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.2 | +0.54% (+5 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.2 | -0.79% (-8 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.67 | +0.27% (+3 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.67 | +0.35% (+3 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.67 | -0.60% (-6 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 751.4 | +0.18% (+2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 751.4 | +0.25% (+3 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 751.4 | -0.50% (-5 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 107.72 | +2.19% (+22 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 107.72 | +2.37% (+24 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 107.72 | -2.82% (-28 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 131.24 | +4.37% (+44 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 131.24 | +4.55% (+45 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 131.24 | -5.00% (-50 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.78 | +1.35% (+13 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.78 | +1.52% (+15 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.78 | -1.97% (-20 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.95 | +2.12% (+21 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.95 | +2.30% (+23 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.95 | -2.75% (-27 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.8 | -1.24% (-12 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.8 | -1.07% (-11 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.8 | +0.62% (+6 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 73.89 | -2.40% (-24 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 73.89 | -2.23% (-22 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 73.89 | +1.78% (+18 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32120.0 | -1.39% (-14 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32120.0 | -1.21% (-12 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32120.0 | +0.76% (+8 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.76 | +0.72% (+7 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.76 | +0.90% (+9 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.76 | -1.35% (-14 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.1 | +1.32% (+13 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.1 | +1.49% (+15 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.1 | -1.94% (-19 PLN) |
- Suma długich w USD: -273
- Suma długich w EUR: +2
- Suma długich w PLN: +30

To nie jest porada inwestycyjna.