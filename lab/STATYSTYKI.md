# Laboratorium na papierze: stan na 2026-12-28 16:25 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 432, na zysk: 137, na stratę: 295; pozycji, które były na minusie i zamknęły się na plusie: 125.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 53 | 17 / 36 | -1.433% | -4,34…+1,47% | -0.97 | 17% | 17 | -566 USD, -193 PLN |
| H2 RSI odbicie | 21 | 1 / 20 | -11.464% | -19,95…-2,98% | -2.65 | <1% | 1 | -1004 USD, -1404 PLN |
| H3 wybicie 20 świec | 96 | 37 / 59 | +0.576% | -3,28…+4,43% | 0.29 | 61% | 34 | -1515 USD, -172 EUR, +2239 PLN |
| H4 kup i sprzedaj naraz | 201 | 69 / 132 | -0.613% | -4,50…+3,27% | -0.31 | 38% | 60 | -3218 USD, +1986 PLN |
| H5 powrót do średniej | 61 | 13 / 48 | -5.519% | -8,88…-2,16% | -3.22 | <1% | 13 | -1958 USD, -1409 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 172 | 66 / 106 | -0.237% | -0,42…-0,05% | -2.53 | <1% | 61 | -307 USD, -2 EUR, -99 PLN |
| kupno | 88 | 13 / 75 | -1.471% | -1,70…-1,24% | -12.6 | <1% | 10 | -1296 USD, -35 EUR, +36 PLN |
| opcja | 172 | 58 / 114 | -3.204% | -8,57…+2,16% | -1.17 | 12% | 54 | -6658 USD, -135 EUR, +1282 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| krypto | 77 | 22 / 55 | -0.683% | -0,89…-0,47% | -6.35 | <1% | 6 | -526 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.908% | -3,36…-0,46% | -2.58 | <1% | 0 | -172 EUR |
| GPW | 52 | 21 / 31 | +2.345% | -14,25…+18,94% | 0.28 | 61% | 12 | +1219 PLN |
| krypto | 371 | 116 / 255 | -2.227% | -3,15…-1,31% | -4.75 | <1% | 113 | -8261 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 84 | 41 / 43 | +0.178% | -0,10…+0,46% | 1.23 | 89% | 39 | +301 USD, -152 PLN |
| CFD · wzrost | 88 | 25 / 63 | -0.633% | -0,84…-0,42% | -5.96 | <1% | 22 | -607 USD, -2 EUR, +52 PLN |
| kupno · wzrost | 88 | 13 / 75 | -1.471% | -1,70…-1,24% | -12.6 | <1% | 10 | -1296 USD, -35 EUR, +36 PLN |
| opcja · spadek | 84 | 36 / 48 | -4.302% | -9,14…+0,54% | -1.74 | 4% | 35 | +1651 USD, -5265 PLN |
| opcja · wzrost | 88 | 22 / 66 | -2.155% | -11,59…+7,28% | -0.45 | 33% | 19 | -8310 USD, -135 EUR, +6548 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.662% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 51 | 17 / 34 | -1.110% | -4,06…+1,84% | -0.74 | 23% | 17 | -566 USD |
| H2 RSI odbicie · GPW | 6 | 0 / 6 | -23.392% | -50,42…+3,64% | -1.7 | 4% | 0 | -1404 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.692% | -10,91…-2,47% | -3.11 | <1% | 1 | -1004 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.908% | -3,36…-0,46% | -2.58 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · GPW | 15 | 12 / 3 | +14.928% | -7,59…+37,44% | 1.3 | 90% | 9 | +2239 PLN |
| H3 wybicie 20 świec · krypto | 72 | 25 / 47 | -2.104% | -3,79…-0,41% | -2.44 | <1% | 25 | -1515 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.633% | -23,88…+41,15% | 0.52 | 70% | 3 | +1986 PLN |
| H4 kup i sprzedaj naraz · krypto | 178 | 60 / 118 | -1.808% | -3,22…-0,40% | -2.51 | <1% | 57 | -3218 USD |
| H5 powrót do średniej · GPW | 6 | 0 / 6 | -23.477% | -50,51…+3,56% | -1.7 | 4% | 0 | -1409 PLN |
| H5 powrót do średniej · krypto | 55 | 13 / 42 | -3.560% | -5,49…-1,63% | -3.62 | <1% | 13 | -1958 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 12 | 6 / 6 | +22.647% | -48,15…+93,44% | 0.63 | 74% | 3 | +2718 PLN |
| panika | 80 | 23 / 57 | -2.576% | -4,39…-0,77% | -2.79 | <1% | 22 | -1712 USD, -172 EUR, -177 PLN |
| trend spadkowy | 338 | 108 / 230 | -2.223% | -3,31…-1,13% | -3.99 | <1% | 100 | -6549 USD, -964 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.885% | -7,97…+4,20% | -0.61 | 27% | 5 | -226 USD |
| H1 przecięcie średnich · trend spadkowy | 41 | 12 / 29 | -1.301% | -4,65…+2,04% | -0.76 | 22% | 12 | -340 USD, -193 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.689% | -18,72…+3,34% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 16 | 1 / 15 | -8.037% | -12,89…-3,18% | -3.24 | <1% | 1 | -773 USD, -513 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 22 | 3 / 19 | -2.685% | -5,08…-0,29% | -2.2 | 1% | 3 | -242 USD, -172 EUR, -177 PLN |
| H3 wybicie 20 świec · trend spadkowy | 71 | 31 / 40 | -0.799% | -2,83…+1,24% | -0.77 | 22% | 28 | -1272 USD, +705 PLN |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 35 | 13 / 22 | -1.934% | -4,91…+1,04% | -1.28 | 10% | 12 | -677 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 159 | 53 / 106 | -1.878% | -3,60…-0,16% | -2.14 | 2% | 48 | -2541 USD, -445 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.200% | -9,35…+0,95% | -1.6 | 5% | 2 | -336 USD |
| H5 powrót do średniej · trend spadkowy | 51 | 11 / 40 | -4.196% | -6,46…-1,93% | -3.63 | <1% | 11 | -1622 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 27 | 0 / 27 | -5.421% | -7,57…-3,27% | -4.93 | <1% | 0 | -1212 USD, -75 EUR, -177 PLN |
| koszty | 52 | 0 / 52 | -1.814% | -2,49…-1,14% | -5.26 | <1% | 0 | -847 USD, -97 EUR |
| stop | 204 | 0 / 204 | -8.742% | -10,44…-7,04% | -10.08 | <1% | 0 | -12609 USD, -5224 PLN |
| sygnał | 12 | 0 / 12 | -6.756% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 17 | -0.046 pkt % | -0.12 | nie |
| H1 przecięcie średnich | kupno | 7 | +0.247 pkt % | 0.44 | nie |
| H1 przecięcie średnich | opcja | 17 | -0.144 pkt % | -0.04 | nie |
| H2 RSI odbicie | CFD | 7 | -0.279 pkt % | -2.94 | nie |
| H2 RSI odbicie | kupno | 5 | -0.359 pkt % | -3.18 | nie |
| H2 RSI odbicie | opcja | 7 | -3.848 pkt % | -2.98 | nie |
| H3 wybicie 20 świec | CFD | 31 | +0.136 pkt % | 0.62 | nie |
| H3 wybicie 20 świec | kupno | 10 | -0.337 pkt % | -2.01 | nie |
| H3 wybicie 20 świec | opcja | 31 | +0.681 pkt % | 0.27 | nie |
| H4 kup i sprzedaj naraz | CFD | 59 | +0.522 pkt % | 2.88 | tak |
| H4 kup i sprzedaj naraz | kupno | 30 | +0.387 pkt % | 1.69 | nie |
| H4 kup i sprzedaj naraz | opcja | 59 | +6.183 pkt % | 3.23 | tak |
| H5 powrót do średniej | CFD | 21 | +0.284 pkt % | 1.1 | nie |
| H5 powrót do średniej | kupno | 14 | +0.010 pkt % | 0.03 | nie |
| H5 powrót do średniej | opcja | 21 | +3.294 pkt % | 1.21 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 48501.0508 | -2.93% (-29 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48501.0508 | -3.10% (-31 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48501.0508 | +2.37% (+24 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1539.52 | -3.24% (-32 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1539.52 | -3.41% (-34 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1539.52 | +2.68% (+27 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.82 | -4.25% (-42 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.82 | -4.41% (-44 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.82 | +3.68% (+37 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7595 | -7.39% (-74 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7595 | -7.55% (-76 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7595 | +6.82% (+68 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 457.12 | -2.35% (-24 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 457.12 | -2.52% (-25 USD) |
| BNB-USD | CFD | spadek | 467.17 | 457.12 | +1.79% (+18 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.047 | -6.77% (-68 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.047 | -6.93% (-69 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.047 | +6.20% (+62 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.8832 | -0.97% (-10 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.8832 | -0.97% (-10 USD) |
| AAPL | CFD | spadek | 346.89 | 343.8832 | +0.77% (+8 USD) |
| MSFT | kupno | wzrost | 465.9225 | 465.0 | -0.30% (-3 USD) |
| MSFT | CFD | wzrost | 465.9225 | 465.0 | -0.30% (-3 USD) |
| MSFT | CFD | spadek | 465.9225 | 465.0 | +0.10% (+1 USD) |
| NVDA | kupno | wzrost | 138.655 | 139.825 | +0.74% (+7 USD) |
| NVDA | CFD | wzrost | 138.655 | 139.825 | +0.74% (+7 USD) |
| NVDA | CFD | spadek | 138.655 | 139.825 | -0.94% (-9 USD) |
| AMZN | kupno | wzrost | 272.18 | 274.755 | +0.85% (+8 USD) |
| AMZN | CFD | wzrost | 272.18 | 274.755 | +0.85% (+8 USD) |
| AMZN | CFD | spadek | 272.18 | 274.755 | -1.05% (-10 USD) |
| TSLA | kupno | wzrost | 388.907 | 381.27 | -2.06% (-21 USD) |
| TSLA | CFD | wzrost | 388.907 | 381.27 | -2.06% (-21 USD) |
| TSLA | CFD | spadek | 388.907 | 381.27 | +1.86% (+19 USD) |
| META | kupno | wzrost | 726.67 | 729.03 | +0.22% (+2 USD) |
| META | CFD | wzrost | 726.67 | 729.03 | +0.22% (+2 USD) |
| META | CFD | spadek | 726.67 | 729.03 | -0.42% (-4 USD) |
| JPM | kupno | wzrost | 310.37 | 311.41 | +0.24% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.41 | +0.24% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.41 | -0.44% (-4 USD) |
| XOM | kupno | wzrost | 161.56 | 160.59 | -0.70% (-7 USD) |
| XOM | CFD | wzrost | 161.56 | 160.59 | -0.70% (-7 USD) |
| XOM | CFD | spadek | 161.56 | 160.59 | +0.50% (+5 USD) |
| SPY | kupno | wzrost | 736.57 | 737.3 | -0.00% (-0 USD) |
| SPY | CFD | wzrost | 736.57 | 737.3 | +0.04% (+0 USD) |
| SPY | CFD | spadek | 736.57 | 737.3 | -0.16% (-2 USD) |
| QQQ | kupno | wzrost | 676.042 | 676.2805 | -0.06% (-1 USD) |
| QQQ | CFD | wzrost | 676.042 | 676.2805 | -0.02% (-0 USD) |
| QQQ | CFD | spadek | 676.042 | 676.2805 | -0.10% (-1 USD) |
| IWM | kupno | wzrost | 267.23 | 268.085 | +0.22% (+2 USD) |
| IWM | CFD | wzrost | 267.23 | 268.085 | +0.26% (+3 USD) |
| IWM | CFD | spadek | 267.23 | 268.085 | -0.38% (-4 USD) |
| GLD | kupno | wzrost | 328.95 | 328.7124 | -0.17% (-2 USD) |
| GLD | CFD | wzrost | 328.95 | 328.7124 | -0.13% (-1 USD) |
| GLD | CFD | spadek | 328.95 | 328.7124 | +0.01% (+0 USD) |
| TLT | kupno | wzrost | 79.748 | 79.67 | -0.20% (-2 USD) |
| TLT | CFD | wzrost | 79.748 | 79.67 | -0.16% (-2 USD) |
| TLT | CFD | spadek | 79.748 | 79.67 | +0.04% (+0 USD) |
| EEM | kupno | wzrost | 56.26 | 56.47 | +0.27% (+3 USD) |
| EEM | CFD | wzrost | 56.26 | 56.47 | +0.31% (+3 USD) |
| EEM | CFD | spadek | 56.26 | 56.47 | -0.43% (-4 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.44 | +0.02% (+0 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.44 | +0.11% (+1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.44 | -0.33% (-3 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.205 | -0.08% (-1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.205 | +0.01% (+0 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.205 | -0.23% (-2 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 748.62 | -0.19% (-2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 748.62 | -0.10% (-1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 748.62 | -0.12% (-1 EUR) |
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
| KGH.WA | CFD | spadek | 236.0 | 238.0 | -1.05% (-11 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.9 | -1.21% (-12 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.9 | -1.02% (-10 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.9 | +0.60% (+6 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.89 | -1.08% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.89 | -0.88% (-9 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.89 | +0.47% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32320.0 | -0.77% (-8 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32320.0 | -0.58% (-6 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32320.0 | +0.16% (+2 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.71 | +0.59% (+6 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.71 | +0.78% (+8 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.71 | -1.20% (-12 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.6 | +0.73% (+7 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.6 | +0.93% (+9 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.6 | -1.34% (-13 PLN) |
- Suma długich w USD: -356
- Suma długich w EUR: -9
- Suma długich w PLN: -6

To nie jest porada inwestycyjna.