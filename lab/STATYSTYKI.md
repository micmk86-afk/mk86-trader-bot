# Laboratorium na papierze: stan na 2026-12-29 07:52 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 517, na zysk: 166, na stratę: 351; pozycji, które były na minusie i zamknęły się na plusie: 154.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 58 | 17 / 41 | -1.795% | -4,53…+0,94% | -1.29 | 10% | 17 | -847 USD, -194 PLN |
| H2 RSI odbicie | 27 | 6 / 21 | -8.312% | -15,29…-1,34% | -2.34 | <1% | 6 | -840 USD, -1404 PLN |
| H3 wybicie 20 świec | 126 | 46 / 80 | +0.061% | -2,93…+3,05% | 0.04 | 52% | 43 | -2005 USD, -172 EUR, +2254 PLN |
| H4 kup i sprzedaj naraz | 237 | 82 / 155 | -0.926% | -4,25…+2,40% | -0.55 | 29% | 73 | -4203 USD, +2007 PLN |
| H5 powrót do średniej | 69 | 15 / 54 | -5.293% | -8,35…-2,23% | -3.39 | <1% | 15 | -2243 USD, -1409 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 204 | 79 / 125 | -0.223% | -0,39…-0,06% | -2.66 | <1% | 74 | -353 USD, -2 EUR, -99 PLN |
| kupno | 109 | 17 / 92 | -1.343% | -1,55…-1,14% | -12.8 | <1% | 14 | -1466 USD, -35 EUR, +37 PLN |
| opcja | 204 | 70 / 134 | -3.499% | -8,07…+1,07% | -1.5 | 7% | 66 | -8320 USD, -135 EUR, +1316 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 94 | 32 / 62 | -0.507% | -0,71…-0,30% | -4.81 | <1% | 10 | -477 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 52 | 21 / 31 | +2.412% | -14,18…+19,00% | 0.29 | 61% | 12 | +1254 PLN |
| akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| krypto | 438 | 143 / 295 | -2.094% | -2,92…-1,27% | -4.96 | <1% | 140 | -9170 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 95 | 43 / 52 | +0.086% | -0,18…+0,35% | 0.64 | 74% | 41 | +233 USD, -152 PLN |
| CFD · wzrost | 109 | 36 / 73 | -0.491% | -0,68…-0,30% | -5.02 | <1% | 33 | -586 USD, -2 EUR, +53 PLN |
| kupno · wzrost | 109 | 17 / 92 | -1.343% | -1,55…-1,14% | -12.8 | <1% | 14 | -1466 USD, -35 EUR, +37 PLN |
| opcja · spadek | 95 | 38 / 57 | -5.024% | -9,38…-0,67% | -2.26 | 1% | 37 | +478 USD, -5250 PLN |
| opcja · wzrost | 109 | 32 / 77 | -2.170% | -9,85…+5,51% | -0.55 | 29% | 29 | -8798 USD, -135 EUR, +6567 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.677% | – | – | – | 0 | -194 PLN |
| H1 przecięcie średnich · krypto | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie · GPW | 6 | 0 / 6 | -23.402% | -50,43…+3,62% | -1.7 | 4% | 0 | -1404 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -4.001% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 15 | 12 / 3 | +15.026% | -7,47…+37,53% | 1.31 | 90% | 9 | +2254 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 89 | 32 / 57 | -1.701% | -3,14…-0,26% | -2.31 | 1% | 32 | -1514 USD |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.728% | -23,77…+41,23% | 0.53 | 70% | 3 | +2007 PLN |
| H4 kup i sprzedaj naraz · krypto | 211 | 73 / 138 | -1.871% | -3,15…-0,59% | -2.87 | <1% | 70 | -3947 USD |
| H5 powrót do średniej · GPW | 6 | 0 / 6 | -23.486% | -50,52…+3,54% | -1.7 | 4% | 0 | -1409 PLN |
| H5 powrót do średniej · krypto | 63 | 15 / 48 | -3.561% | -5,43…-1,70% | -3.74 | <1% | 15 | -2243 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 12 | 6 / 6 | +22.647% | -48,15…+93,44% | 0.63 | 74% | 3 | +2718 PLN |
| panika | 88 | 28 / 60 | -2.372% | -4,07…-0,67% | -2.73 | <1% | 27 | -1750 USD, -172 EUR, -166 PLN |
| trend spadkowy | 410 | 132 / 278 | -2.188% | -3,15…-1,23% | -4.48 | <1% | 124 | -8014 USD, -958 PLN |
| trend wzrostowy | 7 | 0 / 7 | -10.210% | -19,60…-0,82% | -2.13 | 2% | 0 | -376 USD, -339 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.873% | -7,99…+4,24% | -0.6 | 27% | 5 | -225 USD |
| H1 przecięcie średnich · trend spadkowy | 46 | 12 / 34 | -1.774% | -4,86…+1,31% | -1.13 | 13% | 12 | -623 USD, -194 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.708% | -18,77…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 22 | 6 / 16 | -5.102% | -9,23…-0,97% | -2.42 | <1% | 6 | -609 USD, -513 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 25 | 5 / 20 | -2.115% | -4,30…+0,07% | -1.9 | 3% | 5 | -191 USD, -172 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 93 | 38 / 55 | -0.785% | -2,44…+0,87% | -0.93 | 18% | 35 | -1438 USD, +709 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.513% | -15,73…+0,71% | -1.79 | 4% | 0 | -376 USD |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 40 | 16 / 24 | -1.918% | -4,65…+0,82% | -1.37 | 9% | 15 | -767 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 190 | 63 / 127 | -2.041% | -3,58…-0,50% | -2.6 | <1% | 58 | -3436 USD, -442 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -16.952% | – | – | – | 0 | -339 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.192% | -9,35…+0,97% | -1.59 | 6% | 2 | -335 USD |
| H5 powrót do średniej · trend spadkowy | 59 | 13 / 46 | -4.112% | -6,25…-1,98% | -3.77 | <1% | 13 | -1908 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 44 | 0 / 44 | -5.420% | -7,16…-3,68% | -6.1 | <1% | 0 | -2144 USD, -75 EUR, -166 PLN |
| koszty | 66 | 0 / 66 | -1.678% | -2,25…-1,11% | -5.78 | <1% | 0 | -1010 USD, -97 EUR |
| stop | 229 | 0 / 229 | -8.688% | -10,24…-7,13% | -10.94 | <1% | 0 | -14687 USD, -5208 PLN |
| sygnał | 12 | 0 / 12 | -5.809% | -9,73…-1,89% | -2.9 | <1% | 0 | -504 USD, -194 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 19 | +0.587 pkt % | 1.23 | nie |
| H1 przecięcie średnich | kupno | 8 | +0.263 pkt % | 0.59 | nie |
| H1 przecięcie średnich | opcja | 19 | +7.520 pkt % | 1.44 | nie |
| H2 RSI odbicie | CFD | 8 | -0.300 pkt % | -3.29 | nie |
| H2 RSI odbicie | kupno | 6 | -0.373 pkt % | -3.6 | nie |
| H2 RSI odbicie | opcja | 8 | -4.108 pkt % | -3.54 | nie |
| H3 wybicie 20 świec | CFD | 39 | +0.163 pkt % | 0.79 | nie |
| H3 wybicie 20 świec | kupno | 18 | -0.223 pkt % | -1.05 | nie |
| H3 wybicie 20 świec | opcja | 39 | +0.688 pkt % | 0.29 | nie |
| H4 kup i sprzedaj naraz | CFD | 66 | +0.473 pkt % | 2.31 | tak |
| H4 kup i sprzedaj naraz | kupno | 32 | +0.125 pkt % | 0.44 | nie |
| H4 kup i sprzedaj naraz | opcja | 66 | +5.576 pkt % | 2.54 | tak |
| H5 powrót do średniej | CFD | 24 | +0.044 pkt % | 0.16 | nie |
| H5 powrót do średniej | kupno | 17 | -0.259 pkt % | -0.8 | nie |
| H5 powrót do średniej | opcja | 24 | +0.792 pkt % | 0.28 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48882.8203 | -2.16% (-22 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48882.8203 | -2.34% (-23 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48882.8203 | +1.58% (+16 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1569.91 | -1.32% (-13 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1569.91 | -1.50% (-15 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1569.91 | +0.74% (+7 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.03 | -2.27% (-23 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.03 | -2.45% (-25 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.03 | +1.69% (+17 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7664 | -6.53% (-65 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7664 | -6.71% (-67 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7664 | +5.95% (+60 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 462.36 | -1.29% (-13 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 462.36 | -1.47% (-15 USD) |
| BNB-USD | CFD | spadek | 467.44 | 462.36 | +0.71% (+7 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0474 | -5.89% (-59 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0474 | -6.07% (-61 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0474 | +5.31% (+53 USD) |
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
- Suma długich w USD: -243
- Suma długich w EUR: -6
- Suma długich w PLN: -7

To nie jest porada inwestycyjna.