# Laboratorium na papierze: stan na 2026-12-29 10:36 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 595, na zysk: 187, na stratę: 408; pozycji, które były na minusie i zamknęły się na plusie: 172.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 70 | 20 / 50 | -2.071% | -4,59…+0,45% | -1.61 | 5% | 20 | -1533 USD, +83 PLN |
| H2 RSI odbicie | 33 | 6 / 27 | -9.528% | -15,66…-3,39% | -3.04 | <1% | 6 | -840 USD, -567 EUR, -1737 PLN |
| H3 wybicie 20 świec | 132 | 49 / 83 | +0.072% | -2,81…+2,96% | 0.05 | 52% | 46 | -2229 USD, -171 EUR, +2495 PLN |
| H4 kup i sprzedaj naraz | 275 | 91 / 184 | -1.364% | -4,34…+1,61% | -0.9 | 18% | 79 | -5175 USD, -567 EUR, +1990 PLN |
| H5 powrót do średniej | 83 | 21 / 62 | -5.498% | -8,35…-2,65% | -3.78 | <1% | 21 | -1978 USD, -567 EUR, -2018 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 235 | 87 / 148 | -0.249% | -0,40…-0,10% | -3.19 | <1% | 81 | -450 USD, -38 EUR, -96 PLN |
| kupno | 125 | 22 / 103 | -1.301% | -1,51…-1,09% | -12.05 | <1% | 18 | -1674 USD, -35 EUR, +83 PLN |
| opcja | 235 | 78 / 157 | -4.536% | -8,67…-0,40% | -2.15 | 2% | 73 | -9631 USD, -1799 EUR, +771 PLN |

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
| GPW | 85 | 36 / 49 | +0.892% | -9,60…+11,38% | 0.17 | 57% | 24 | +759 PLN |
| akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| krypto | 471 | 149 / 322 | -2.290% | -3,09…-1,49% | -5.64 | <1% | 146 | -10787 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 110 | 46 / 64 | +0.019% | -0,22…+0,25% | 0.16 | 56% | 44 | +263 USD, -36 EUR, -207 PLN |
| CFD · wzrost | 125 | 41 / 84 | -0.484% | -0,68…-0,29% | -4.96 | <1% | 37 | -713 USD, -2 EUR, +111 PLN |
| kupno · wzrost | 125 | 22 / 103 | -1.301% | -1,51…-1,09% | -12.05 | <1% | 18 | -1674 USD, -35 EUR, +83 PLN |
| opcja · spadek | 110 | 41 / 69 | -6.987% | -11,00…-2,98% | -3.41 | <1% | 40 | +713 USD, -1665 EUR, -6734 PLN |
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
| H4 kup i sprzedaj naraz · GPW | 42 | 18 / 24 | +4.738% | -13,57…+23,05% | 0.51 | 69% | 9 | +1990 PLN |
| H4 kup i sprzedaj naraz · krypto | 226 | 73 / 153 | -2.177% | -3,40…-0,95% | -3.48 | <1% | 70 | -4919 USD |
| H5 powrót do średniej · ETF Europa | 4 | 0 / 4 | -14.171% | -29,54…+1,19% | -1.81 | 4% | 0 | -567 EUR |
| H5 powrót do średniej · GPW | 10 | 0 / 10 | -20.181% | -37,10…-3,26% | -2.34 | <1% | 0 | -2018 PLN |
| H5 powrót do średniej · krypto | 69 | 21 / 48 | -2.867% | -4,67…-1,06% | -3.11 | <1% | 21 | -1978 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 16 | 6 / 10 | +14.830% | -38,20…+67,86% | 0.55 | 71% | 3 | +2373 PLN |
| panika | 110 | 30 / 80 | -3.967% | -5,77…-2,16% | -4.3 | <1% | 29 | -2090 USD, -1872 EUR, -401 PLN |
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
| H4 kup i sprzedaj naraz · boczny | 7 | 3 / 4 | +35.684% | -71,55…+142,92% | 0.65 | 74% | 0 | +2498 PLN |
| H4 kup i sprzedaj naraz · panika | 49 | 16 / 33 | -3.565% | -6,37…-0,76% | -2.49 | <1% | 15 | -944 USD, -567 EUR, -236 PLN |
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
| stop | 284 | 0 / 284 | -9.087% | -10,50…-7,68% | -12.65 | <1% | 0 | -16568 USD, -1700 EUR, -7539 PLN |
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
| H1 przecięcie średnich | CFD | 23 | +0.490 pkt % | 1.23 | nie |
| H1 przecięcie średnich | kupno | 12 | +0.185 pkt % | 0.59 | nie |
| H1 przecięcie średnich | opcja | 23 | +6.190 pkt % | 1.43 | nie |
| H2 RSI odbicie | CFD | 11 | -0.349 pkt % | -2.51 | nie |
| H2 RSI odbicie | kupno | 6 | -0.542 pkt % | -2.35 | nie |
| H2 RSI odbicie | opcja | 11 | -4.566 pkt % | -3.24 | nie |
| H3 wybicie 20 świec | CFD | 41 | +0.158 pkt % | 0.81 | nie |
| H3 wybicie 20 świec | kupno | 20 | -0.195 pkt % | -1.01 | nie |
| H3 wybicie 20 świec | opcja | 41 | +0.456 pkt % | 0.2 | nie |
| H4 kup i sprzedaj naraz | CFD | 91 | +0.397 pkt % | 2.57 | tak |
| H4 kup i sprzedaj naraz | kupno | 54 | +0.173 pkt % | 0.95 | nie |
| H4 kup i sprzedaj naraz | opcja | 91 | +5.046 pkt % | 3.07 | tak |
| H5 powrót do średniej | CFD | 28 | +0.204 pkt % | 0.77 | nie |
| H5 powrót do średniej | kupno | 16 | -0.295 pkt % | -0.86 | nie |
| H5 powrót do średniej | opcja | 28 | +1.880 pkt % | 0.68 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48607.7188 | -2.71% (-27 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48607.7188 | -2.90% (-29 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48607.7188 | +2.13% (+21 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1556.89 | -2.14% (-21 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1556.89 | -2.32% (-23 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1556.89 | +1.55% (+16 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.77 | -2.70% (-27 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.77 | -2.88% (-29 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.77 | +2.11% (+21 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7598 | -7.34% (-73 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7598 | -7.52% (-75 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7598 | +6.75% (+68 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 462.36 | -1.29% (-13 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 462.36 | -1.47% (-15 USD) |
| BNB-USD | CFD | spadek | 467.44 | 462.36 | +0.70% (+7 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0469 | -6.87% (-69 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0469 | -7.05% (-71 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0469 | +6.28% (+63 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 172.1 | +0.41% (+4 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.1 | +0.48% (+5 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.1 | -0.73% (-7 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.6 | +0.22% (+2 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.6 | +0.29% (+3 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.6 | -0.55% (-5 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 750.88 | +0.11% (+1 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 750.88 | +0.18% (+2 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 750.88 | -0.44% (-4 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.32 | +2.76% (+28 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.32 | +2.94% (+29 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.32 | -3.39% (-34 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 131.68 | +4.73% (+47 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 131.68 | +4.90% (+49 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 131.68 | -5.35% (-54 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.12 | +1.85% (+18 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.12 | +2.02% (+20 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.12 | -2.47% (-25 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 242.45 | +2.33% (+23 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 242.45 | +2.51% (+25 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 242.45 | -2.96% (-30 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.9 | -1.21% (-12 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.9 | -1.03% (-10 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.9 | +0.58% (+6 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.16 | -2.04% (-20 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.16 | -1.87% (-19 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.16 | +1.42% (+14 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32520.0 | -0.15% (-2 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32520.0 | +0.02% (+0 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32520.0 | -0.47% (-5 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.09 | +1.61% (+16 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.09 | +1.78% (+18 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.09 | -2.23% (-22 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.5 | +1.78% (+18 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.5 | +1.96% (+20 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.5 | -2.41% (-24 PLN) |
- Suma długich w USD: -279
- Suma długich w EUR: -0
- Suma długich w PLN: +76

To nie jest porada inwestycyjna.