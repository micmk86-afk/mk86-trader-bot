# Laboratorium na papierze: stan na 2026-12-29 08:42 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 540, na zysk: 172, na stratę: 368; pozycji, które były na minusie i zamknęły się na plusie: 160.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich | 67 | 17 / 50 | -2.576% | -5,09…-0,06% | -2.01 | 2% | 17 | -1533 USD, -193 PLN |
| H2 RSI odbicie | 27 | 6 / 21 | -8.310% | -15,29…-1,33% | -2.33 | <1% | 6 | -840 USD, -1404 PLN |
| H3 wybicie 20 świec | 129 | 46 / 83 | -0.117% | -3,05…+2,81% | -0.08 | 47% | 43 | -2229 USD, -172 EUR, +2250 PLN |
| H4 kup i sprzedaj naraz | 240 | 82 / 158 | -1.004% | -4,29…+2,28% | -0.6 | 27% | 73 | -4396 USD, +1986 PLN |
| H5 powrót do średniej | 75 | 21 / 54 | -4.516% | -7,40…-1,63% | -3.07 | <1% | 21 | -1978 USD, -1409 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 213 | 82 / 131 | -0.236% | -0,40…-0,07% | -2.88 | <1% | 77 | -399 USD, -2 EUR, -101 PLN |
| kupno | 114 | 17 / 97 | -1.390% | -1,59…-1,19% | -13.58 | <1% | 14 | -1587 USD, -35 EUR, +37 PLN |
| opcja | 213 | 73 / 140 | -3.702% | -8,10…+0,69% | -1.65 | 5% | 69 | -8991 USD, -135 EUR, +1240 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 99 | 32 / 67 | -0.553% | -0,75…-0,35% | -5.42 | <1% | 10 | -547 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 54 | 21 / 33 | +2.177% | -13,79…+18,15% | 0.27 | 61% | 12 | +1176 PLN |
| akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| krypto | 459 | 149 / 310 | -2.180% | -2,99…-1,37% | -5.29 | <1% | 146 | -10008 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 99 | 46 / 53 | +0.110% | -0,14…+0,36% | 0.85 | 80% | 44 | +263 USD, -154 PLN |
| CFD · wzrost | 114 | 36 / 78 | -0.536% | -0,72…-0,35% | -5.61 | <1% | 33 | -662 USD, -2 EUR, +53 PLN |
| kupno · wzrost | 114 | 17 / 97 | -1.390% | -1,59…-1,19% | -13.58 | <1% | 14 | -1587 USD, -35 EUR, +37 PLN |
| opcja · spadek | 99 | 41 / 58 | -4.651% | -8,86…-0,44% | -2.17 | 2% | 40 | +713 USD, -5318 PLN |
| opcja · wzrost | 114 | 32 / 82 | -2.878% | -10,24…+4,49% | -0.77 | 22% | 29 | -9704 USD, -135 EUR, +6558 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.662% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 63 | 17 / 46 | -2.081% | -4,64…+0,48% | -1.6 | 5% | 17 | -1311 USD |
| H2 RSI odbicie · GPW | 6 | 0 / 6 | -23.392% | -50,42…+3,64% | -1.7 | 4% | 0 | -1404 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -4.001% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 15 | 12 / 3 | +15.001% | -7,49…+37,49% | 1.31 | 90% | 9 | +2250 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.745% | -9,06…+1,57% | -1.38 | 8% | 2 | -412 USD |
| H3 wybicie 20 świec · krypto | 92 | 32 / 60 | -1.889% | -3,33…-0,45% | -2.58 | <1% | 32 | -1738 USD |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.633% | -23,88…+41,15% | 0.52 | 70% | 3 | +1986 PLN |
| H4 kup i sprzedaj naraz · krypto | 214 | 73 / 141 | -1.935% | -3,20…-0,67% | -2.99 | <1% | 70 | -4140 USD |
| H5 powrót do średniej · GPW | 6 | 0 / 6 | -23.477% | -50,51…+3,56% | -1.7 | 4% | 0 | -1409 PLN |
| H5 powrót do średniej · krypto | 69 | 21 / 48 | -2.867% | -4,67…-1,06% | -3.11 | <1% | 21 | -1978 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 14 | 6 / 8 | +19.021% | -41,47…+79,51% | 0.62 | 73% | 3 | +2663 PLN |
| panika | 93 | 30 / 63 | -2.420% | -4,07…-0,77% | -2.88 | <1% | 29 | -1913 USD, -172 EUR, -166 PLN |
| trend spadkowy | 426 | 136 / 290 | -2.266% | -3,20…-1,33% | -4.74 | <1% | 128 | -8688 USD, -964 PLN |
| trend wzrostowy | 7 | 0 / 7 | -10.466% | -20,25…-0,68% | -2.1 | 2% | 0 | -376 USD, -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -2.731% | – | – | – | 0 | -55 PLN |
| H1 przecięcie średnich · panika | 15 | 5 / 10 | -2.913% | -8,18…+2,35% | -1.08 | 14% | 5 | -437 USD |
| H1 przecięcie średnich · trend spadkowy | 52 | 12 / 40 | -2.479% | -5,37…+0,41% | -1.68 | 5% | 12 | -1096 USD, -193 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.708% | -18,77…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 22 | 6 / 16 | -5.099% | -9,23…-0,97% | -2.42 | <1% | 6 | -609 USD, -513 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 25 | 5 / 20 | -2.115% | -4,30…+0,07% | -1.9 | 3% | 5 | -191 USD, -172 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 96 | 38 / 58 | -0.997% | -2,64…+0,64% | -1.19 | 12% | 35 | -1663 USD, +705 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.513% | -15,73…+0,71% | -1.79 | 4% | 0 | -376 USD |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 40 | 16 / 24 | -1.918% | -4,65…+0,82% | -1.37 | 9% | 15 | -767 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 193 | 63 / 130 | -2.111% | -3,63…-0,59% | -2.72 | <1% | 58 | -3629 USD, -445 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 10 | 4 / 6 | -2.865% | -7,32…+1,59% | -1.26 | 10% | 4 | -287 USD |
| H5 powrót do średniej · trend spadkowy | 63 | 17 / 46 | -3.508% | -5,61…-1,41% | -3.27 | <1% | 17 | -1692 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 44 | 0 / 44 | -5.420% | -7,16…-3,68% | -6.1 | <1% | 0 | -2144 USD, -75 EUR, -166 PLN |
| koszty | 68 | 0 / 68 | -1.709% | -2,27…-1,15% | -5.94 | <1% | 0 | -1010 USD, -97 EUR, -55 PLN |
| stop | 244 | 0 / 244 | -8.612% | -10,10…-7,13% | -11.38 | <1% | 0 | -15789 USD, -5224 PLN |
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
| H1 przecięcie średnich | CFD | 22 | +0.462 pkt % | 1.11 | nie |
| H1 przecięcie średnich | kupno | 11 | +0.101 pkt % | 0.3 | nie |
| H1 przecięcie średnich | opcja | 22 | +6.184 pkt % | 1.36 | nie |
| H2 RSI odbicie | CFD | 8 | -0.300 pkt % | -3.29 | nie |
| H2 RSI odbicie | kupno | 6 | -0.373 pkt % | -3.6 | nie |
| H2 RSI odbicie | opcja | 8 | -4.108 pkt % | -3.53 | nie |
| H3 wybicie 20 świec | CFD | 39 | +0.167 pkt % | 0.81 | nie |
| H3 wybicie 20 świec | kupno | 18 | -0.213 pkt % | -1.0 | nie |
| H3 wybicie 20 świec | opcja | 39 | +0.860 pkt % | 0.37 | nie |
| H4 kup i sprzedaj naraz | CFD | 71 | +0.422 pkt % | 2.2 | tak |
| H4 kup i sprzedaj naraz | kupno | 37 | +0.072 pkt % | 0.29 | nie |
| H4 kup i sprzedaj naraz | opcja | 71 | +5.081 pkt % | 2.47 | tak |
| H5 powrót do średniej | CFD | 26 | +0.237 pkt % | 0.83 | nie |
| H5 powrót do średniej | kupno | 17 | -0.259 pkt % | -0.8 | nie |
| H5 powrót do średniej | opcja | 26 | +2.704 pkt % | 0.92 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48450.5312 | -3.03% (-30 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48450.5312 | -3.21% (-32 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48450.5312 | +2.45% (+24 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1554.4 | -2.29% (-23 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1554.4 | -2.48% (-25 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1554.4 | +1.71% (+17 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.59 | -2.99% (-30 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.59 | -3.17% (-32 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.59 | +2.41% (+24 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.759 | -7.44% (-74 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.759 | -7.62% (-76 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.759 | +6.85% (+69 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 460.33 | -1.72% (-17 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 460.33 | -1.90% (-19 USD) |
| BNB-USD | CFD | spadek | 467.44 | 460.33 | +1.14% (+11 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0469 | -6.91% (-69 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0469 | -7.09% (-71 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0469 | +6.32% (+63 USD) |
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
| VWCE.DE | kupno | wzrost | 171.06 | 171.48 | +0.05% (+0 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.48 | +0.14% (+1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.48 | -0.35% (-4 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.225 | -0.06% (-1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.225 | +0.03% (+0 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.225 | -0.24% (-2 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 748.84 | -0.16% (-2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 748.84 | -0.07% (-1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 748.84 | -0.15% (-1 EUR) |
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
- Suma długich w USD: -292
- Suma długich w EUR: -8
- Suma długich w PLN: -7

To nie jest porada inwestycyjna.