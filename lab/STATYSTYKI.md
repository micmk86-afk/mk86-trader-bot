# Laboratorium na papierze: stan na 2026-12-28 18:14 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 443, na zysk: 139, na stratę: 304; pozycji, które były na minusie i zamknęły się na plusie: 127.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 53 | 17 / 36 | -1.433% | -4,34…+1,47% | -0.97 | 17% | 17 | -566 USD, -193 PLN |
| H2 RSI odbicie | 21 | 1 / 20 | -11.467% | -19,95…-2,98% | -2.65 | <1% | 1 | -1004 USD, -1404 PLN |
| H3 wybicie 20 świec | 98 | 39 / 59 | +0.589% | -3,18…+4,36% | 0.31 | 62% | 36 | -1501 USD, -172 EUR, +2250 PLN |
| H4 kup i sprzedaj naraz | 207 | 69 / 138 | -0.831% | -4,61…+2,95% | -0.43 | 33% | 60 | -3706 USD, +1986 PLN |
| H5 powrót do średniej | 64 | 13 / 51 | -5.695% | -8,94…-2,45% | -3.44 | <1% | 13 | -2236 USD, -1409 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 176 | 67 / 109 | -0.251% | -0,43…-0,07% | -2.72 | <1% | 62 | -341 USD, -2 EUR, -99 PLN |
| kupno | 91 | 13 / 78 | -1.494% | -1,72…-1,27% | -13.1 | <1% | 10 | -1362 USD, -35 EUR, +37 PLN |
| opcja | 176 | 59 / 117 | -3.496% | -8,75…+1,76% | -1.3 | 10% | 55 | -7310 USD, -135 EUR, +1292 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| krypto | 79 | 22 / 57 | -0.703% | -0,91…-0,50% | -6.65 | <1% | 6 | -556 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| ETF USA | 3 | 0 / 3 | -8.522% | -23,13…+6,09% | -1.14 | 13% | 0 | -256 USD |
| GPW | 52 | 21 / 31 | +2.366% | -14,22…+18,96% | 0.28 | 61% | 12 | +1230 PLN |
| krypto | 379 | 118 / 261 | -2.311% | -3,22…-1,40% | -4.97 | <1% | 115 | -8758 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 85 | 42 / 43 | +0.179% | -0,10…+0,46% | 1.26 | 90% | 40 | +303 USD, -152 PLN |
| CFD · wzrost | 91 | 25 / 66 | -0.653% | -0,86…-0,45% | -6.29 | <1% | 22 | -645 USD, -2 EUR, +53 PLN |
| kupno · wzrost | 91 | 13 / 78 | -1.494% | -1,72…-1,27% | -13.1 | <1% | 10 | -1362 USD, -35 EUR, +37 PLN |
| opcja · spadek | 85 | 37 / 48 | -4.236% | -9,02…+0,55% | -1.74 | 4% | 36 | +1665 USD, -5265 PLN |
| opcja · wzrost | 91 | 22 / 69 | -2.805% | -11,96…+6,35% | -0.6 | 27% | 19 | -8975 USD, -135 EUR, +6558 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.662% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 51 | 17 / 34 | -1.110% | -4,06…+1,84% | -0.74 | 23% | 17 | -566 USD |
| H2 RSI odbicie · GPW | 6 | 0 / 6 | -23.392% | -50,42…+3,64% | -1.7 | 4% | 0 | -1404 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.696% | -10,92…-2,47% | -3.11 | <1% | 1 | -1004 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · GPW | 15 | 12 / 3 | +15.001% | -7,49…+37,49% | 1.31 | 90% | 9 | +2250 PLN |
| H3 wybicie 20 świec · krypto | 74 | 27 / 47 | -2.028% | -3,68…-0,38% | -2.41 | <1% | 27 | -1501 USD |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.522% | -23,13…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.633% | -23,88…+41,15% | 0.52 | 70% | 3 | +1986 PLN |
| H4 kup i sprzedaj naraz · krypto | 181 | 60 / 121 | -1.906% | -3,31…-0,51% | -2.67 | <1% | 57 | -3450 USD |
| H5 powrót do średniej · GPW | 6 | 0 / 6 | -23.477% | -50,51…+3,56% | -1.7 | 4% | 0 | -1409 PLN |
| H5 powrót do średniej · krypto | 58 | 13 / 45 | -3.856% | -5,80…-1,91% | -3.88 | <1% | 13 | -2236 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 12 | 6 / 6 | +22.647% | -48,15…+93,44% | 0.63 | 74% | 3 | +2718 PLN |
| panika | 80 | 23 / 57 | -2.563% | -4,37…-0,76% | -2.78 | <1% | 22 | -1712 USD, -172 EUR, -166 PLN |
| trend spadkowy | 349 | 110 / 239 | -2.368% | -3,44…-1,29% | -4.32 | <1% | 102 | -7301 USD, -964 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.885% | -7,97…+4,20% | -0.61 | 27% | 5 | -226 USD |
| H1 przecięcie średnich · trend spadkowy | 41 | 12 / 29 | -1.301% | -4,65…+2,04% | -0.76 | 22% | 12 | -340 USD, -193 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.692% | -18,73…+3,34% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 16 | 1 / 15 | -8.041% | -12,90…-3,18% | -3.24 | <1% | 1 | -774 USD, -513 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 22 | 3 / 19 | -2.636% | -4,99…-0,29% | -2.2 | 1% | 3 | -242 USD, -172 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 73 | 33 / 40 | -0.758% | -2,74…+1,22% | -0.75 | 23% | 30 | -1258 USD, +705 PLN |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 35 | 13 / 22 | -1.934% | -4,91…+1,04% | -1.28 | 10% | 12 | -677 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 165 | 53 / 112 | -2.106% | -3,80…-0,41% | -2.44 | <1% | 48 | -3029 USD, -445 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.201% | -9,35…+0,95% | -1.6 | 5% | 2 | -336 USD |
| H5 powrót do średniej · trend spadkowy | 54 | 11 / 43 | -4.478% | -6,73…-2,23% | -3.9 | <1% | 11 | -1900 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 27 | 0 / 27 | -5.381% | -7,51…-3,25% | -4.95 | <1% | 0 | -1212 USD, -75 EUR, -166 PLN |
| koszty | 52 | 0 / 52 | -1.815% | -2,49…-1,14% | -5.26 | <1% | 0 | -846 USD, -97 EUR |
| stop | 213 | 0 / 213 | -8.733% | -10,38…-7,08% | -10.37 | <1% | 0 | -13379 USD, -5224 PLN |
| sygnał | 12 | 0 / 12 | -6.756% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 18 | -0.018 pkt % | -0.05 | nie |
| H1 przecięcie średnich | kupno | 8 | +0.273 pkt % | 0.56 | nie |
| H1 przecięcie średnich | opcja | 18 | +0.178 pkt % | 0.05 | nie |
| H2 RSI odbicie | CFD | 6 | -0.322 pkt % | -3.23 | nie |
| H2 RSI odbicie | kupno | 4 | -0.444 pkt % | -4.62 | nie |
| H2 RSI odbicie | opcja | 6 | -4.464 pkt % | -3.31 | nie |
| H3 wybicie 20 świec | CFD | 33 | +0.101 pkt % | 0.46 | nie |
| H3 wybicie 20 świec | kupno | 12 | -0.428 pkt % | -2.12 | nie |
| H3 wybicie 20 świec | opcja | 33 | +0.212 pkt % | 0.08 | nie |
| H4 kup i sprzedaj naraz | CFD | 60 | +0.512 pkt % | 2.87 | tak |
| H4 kup i sprzedaj naraz | kupno | 32 | +0.347 pkt % | 1.61 | nie |
| H4 kup i sprzedaj naraz | opcja | 60 | +6.164 pkt % | 3.28 | tak |
| H5 powrót do średniej | CFD | 23 | +0.149 pkt % | 0.59 | nie |
| H5 powrót do średniej | kupno | 15 | -0.063 pkt % | -0.22 | nie |
| H5 powrót do średniej | opcja | 23 | +1.792 pkt % | 0.67 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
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
| BTC-USD | kupno | wzrost | 49864.1797 | 48551.2383 | -2.83% (-28 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48551.2383 | -3.00% (-30 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48551.2383 | +2.27% (+23 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1542.28 | -3.07% (-31 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1542.28 | -3.24% (-32 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1542.28 | +2.50% (+25 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.1 | -3.79% (-38 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.1 | -3.96% (-40 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.1 | +3.22% (+32 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7603 | -7.29% (-73 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7603 | -7.46% (-75 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7603 | +6.72% (+67 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 458.56 | -2.04% (-20 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 458.56 | -2.21% (-22 USD) |
| BNB-USD | CFD | spadek | 467.17 | 458.56 | +1.48% (+15 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0471 | -6.53% (-65 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0471 | -6.70% (-67 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0471 | +5.96% (+60 USD) |
| AAPL | kupno | wzrost | 346.89 | 344.58 | -0.77% (-8 USD) |
| AAPL | CFD | wzrost | 346.89 | 344.58 | -0.77% (-8 USD) |
| AAPL | CFD | spadek | 346.89 | 344.58 | +0.56% (+6 USD) |
| MSFT | kupno | wzrost | 465.9225 | 465.045 | -0.29% (-3 USD) |
| MSFT | CFD | wzrost | 465.9225 | 465.045 | -0.29% (-3 USD) |
| MSFT | CFD | spadek | 465.9225 | 465.045 | +0.09% (+1 USD) |
| NVDA | kupno | wzrost | 138.655 | 140.14 | +0.97% (+10 USD) |
| NVDA | CFD | wzrost | 138.655 | 140.14 | +0.97% (+10 USD) |
| NVDA | CFD | spadek | 138.655 | 140.14 | -1.17% (-12 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.465 | +0.37% (+4 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.465 | +0.37% (+4 USD) |
| AMZN | CFD | spadek | 272.18 | 273.465 | -0.57% (-6 USD) |
| TSLA | kupno | wzrost | 388.907 | 382.12 | -1.85% (-18 USD) |
| TSLA | CFD | wzrost | 388.907 | 382.12 | -1.85% (-18 USD) |
| TSLA | CFD | spadek | 388.907 | 382.12 | +1.64% (+16 USD) |
| META | kupno | wzrost | 726.67 | 728.455 | +0.15% (+1 USD) |
| META | CFD | wzrost | 726.67 | 728.455 | +0.14% (+1 USD) |
| META | CFD | spadek | 726.67 | 728.455 | -0.35% (-3 USD) |
| JPM | kupno | wzrost | 310.37 | 311.2789 | +0.19% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.2789 | +0.19% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.2789 | -0.39% (-4 USD) |
| XOM | kupno | wzrost | 161.56 | 161.08 | -0.40% (-4 USD) |
| XOM | CFD | wzrost | 161.56 | 161.08 | -0.40% (-4 USD) |
| XOM | CFD | spadek | 161.56 | 161.08 | +0.20% (+2 USD) |
| SPY | kupno | wzrost | 736.57 | 737.38 | +0.01% (+0 USD) |
| SPY | CFD | wzrost | 736.57 | 737.38 | +0.05% (+0 USD) |
| SPY | CFD | spadek | 736.57 | 737.38 | -0.17% (-2 USD) |
| QQQ | kupno | wzrost | 676.042 | 675.725 | -0.15% (-1 USD) |
| QQQ | CFD | wzrost | 676.042 | 675.725 | -0.11% (-1 USD) |
| QQQ | CFD | spadek | 676.042 | 675.725 | -0.02% (-0 USD) |
| IWM | kupno | wzrost | 267.23 | 267.45 | -0.02% (-0 USD) |
| IWM | CFD | wzrost | 267.23 | 267.45 | +0.02% (+0 USD) |
| IWM | CFD | spadek | 267.23 | 267.45 | -0.14% (-1 USD) |
| GLD | kupno | wzrost | 328.95 | 328.73 | -0.17% (-2 USD) |
| GLD | CFD | wzrost | 328.95 | 328.73 | -0.13% (-1 USD) |
| GLD | CFD | spadek | 328.95 | 328.73 | +0.00% (+0 USD) |
| TLT | kupno | wzrost | 79.748 | 79.615 | -0.27% (-3 USD) |
| TLT | CFD | wzrost | 79.748 | 79.615 | -0.23% (-2 USD) |
| TLT | CFD | spadek | 79.748 | 79.615 | +0.10% (+1 USD) |
| EEM | kupno | wzrost | 56.26 | 56.465 | +0.26% (+3 USD) |
| EEM | CFD | wzrost | 56.26 | 56.465 | +0.30% (+3 USD) |
| EEM | CFD | spadek | 56.26 | 56.465 | -0.43% (-4 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.62 | +0.13% (+1 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.62 | +0.22% (+2 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.62 | -0.44% (-4 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.325 | +0.01% (+0 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.325 | +0.10% (+1 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.325 | -0.32% (-3 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 749.64 | -0.06% (-1 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 749.64 | +0.04% (+0 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 749.64 | -0.25% (-3 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 106.64 | +1.16% (+12 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 106.64 | +1.35% (+14 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 106.64 | -1.77% (-18 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 128.38 | +2.09% (+21 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 128.38 | +2.28% (+23 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 128.38 | -2.70% (-27 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.64 | +1.14% (+11 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.64 | +1.33% (+13 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.64 | -1.75% (-17 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 238.0 | +0.45% (+4 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 238.0 | +0.64% (+6 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 238.0 | -1.06% (-11 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.9 | -1.21% (-12 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.9 | -1.02% (-10 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.9 | +0.60% (+6 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.89 | -1.08% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.89 | -0.88% (-9 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.89 | +0.47% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32340.0 | -0.71% (-7 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32340.0 | -0.52% (-5 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32340.0 | +0.10% (+1 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.71 | +0.59% (+6 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.71 | +0.78% (+8 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.71 | -1.20% (-12 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.47 | +0.58% (+6 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.47 | +0.77% (+8 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.47 | -1.19% (-12 PLN) |
- Suma długich w USD: -343
- Suma długich w EUR: -6
- Suma długich w PLN: -7

To nie jest porada inwestycyjna.