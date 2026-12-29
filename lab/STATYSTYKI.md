# Laboratorium na papierze: stan na 2026-12-29 06:26 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 506, na zysk: 162, na stratę: 344; pozycji, które były na minusie i zamknęły się na plusie: 150.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 55 | 17 / 38 | -1.784% | -4,67…+1,10% | -1.21 | 11% | 17 | -788 USD, -194 PLN |
| H2 RSI odbicie | 27 | 6 / 21 | -8.312% | -15,29…-1,34% | -2.34 | <1% | 6 | -840 USD, -1404 PLN |
| H3 wybicie 20 świec | 123 | 46 / 77 | +0.116% | -2,94…+3,17% | 0.07 | 53% | 43 | -1940 USD, -172 EUR, +2254 PLN |
| H4 kup i sprzedaj naraz | 234 | 80 / 154 | -0.987% | -4,36…+2,38% | -0.57 | 28% | 71 | -4318 USD, +2007 PLN |
| H5 powrót do średniej | 67 | 13 / 54 | -5.620% | -8,73…-2,51% | -3.54 | <1% | 13 | -2356 USD, -1409 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 200 | 77 / 123 | -0.235% | -0,40…-0,07% | -2.77 | <1% | 72 | -369 USD, -2 EUR, -99 PLN |
| kupno | 106 | 17 / 89 | -1.346% | -1,56…-1,14% | -12.54 | <1% | 14 | -1429 USD, -35 EUR, +37 PLN |
| opcja | 200 | 68 / 132 | -3.631% | -8,29…+1,03% | -1.53 | 6% | 64 | -8444 USD, -135 EUR, +1316 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 91 | 31 / 60 | -0.516% | -0,73…-0,30% | -4.77 | <1% | 10 | -469 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 52 | 21 / 31 | +2.412% | -14,18…+19,00% | 0.29 | 61% | 12 | +1254 PLN |
| akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| krypto | 427 | 139 / 288 | -2.171% | -3,02…-1,32% | -5.03 | <1% | 136 | -9272 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 94 | 42 / 52 | +0.059% | -0,21…+0,32% | 0.44 | 67% | 40 | +207 USD, -152 PLN |
| CFD · wzrost | 106 | 35 / 71 | -0.495% | -0,69…-0,30% | -4.95 | <1% | 32 | -576 USD, -2 EUR, +53 PLN |
| kupno · wzrost | 106 | 17 / 89 | -1.346% | -1,56…-1,14% | -12.54 | <1% | 14 | -1429 USD, -35 EUR, +37 PLN |
| opcja · spadek | 94 | 37 / 57 | -5.386% | -9,78…-0,99% | -2.4 | <1% | 36 | +188 USD, -5250 PLN |
| opcja · wzrost | 106 | 31 / 75 | -2.076% | -9,97…+5,82% | -0.52 | 30% | 28 | -8632 USD, -135 EUR, +6567 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.677% | – | – | – | 0 | -194 PLN |
| H1 przecięcie średnich · krypto | 51 | 17 / 34 | -1.110% | -4,06…+1,84% | -0.74 | 23% | 17 | -566 USD |
| H2 RSI odbicie · GPW | 6 | 0 / 6 | -23.402% | -50,43…+3,62% | -1.7 | 4% | 0 | -1404 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -4.001% | -7,62…-0,38% | -2.17 | 2% | 6 | -840 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 15 | 12 / 3 | +15.026% | -7,47…+37,53% | 1.31 | 90% | 9 | +2254 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| H3 wybicie 20 świec · krypto | 86 | 32 / 54 | -1.682% | -3,13…-0,24% | -2.28 | 1% | 32 | -1447 USD |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.728% | -23,77…+41,23% | 0.53 | 70% | 3 | +2007 PLN |
| H4 kup i sprzedaj naraz · krypto | 208 | 71 / 137 | -1.953% | -3,26…-0,65% | -2.94 | <1% | 68 | -4062 USD |
| H5 powrót do średniej · GPW | 6 | 0 / 6 | -23.486% | -50,52…+3,54% | -1.7 | 4% | 0 | -1409 PLN |
| H5 powrót do średniej · krypto | 61 | 13 / 48 | -3.862% | -5,73…-1,99% | -4.05 | <1% | 13 | -2356 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 12 | 6 / 6 | +22.647% | -48,15…+93,44% | 0.63 | 74% | 3 | +2718 PLN |
| panika | 88 | 28 / 60 | -2.374% | -4,07…-0,68% | -2.75 | <1% | 27 | -1751 USD, -172 EUR, -166 PLN |
| trend spadkowy | 399 | 128 / 271 | -2.274% | -3,26…-1,29% | -4.53 | <1% | 120 | -8113 USD, -958 PLN |
| trend wzrostowy | 7 | 0 / 7 | -10.233% | -19,64…-0,83% | -2.13 | 2% | 0 | -377 USD, -339 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.885% | -7,97…+4,20% | -0.61 | 27% | 5 | -226 USD |
| H1 przecięcie średnich · trend spadkowy | 43 | 12 / 31 | -1.756% | -5,07…+1,56% | -1.04 | 15% | 12 | -562 USD, -194 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.694% | -18,73…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 22 | 6 / 16 | -5.104% | -9,24…-0,97% | -2.42 | <1% | 6 | -609 USD, -513 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 25 | 5 / 20 | -2.096% | -4,26…+0,07% | -1.9 | 3% | 5 | -186 USD, -172 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 90 | 38 / 52 | -0.741% | -2,42…+0,93% | -0.87 | 19% | 35 | -1376 USD, +709 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.545% | -15,81…+0,72% | -1.79 | 4% | 0 | -377 USD |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 40 | 16 / 24 | -1.929% | -4,65…+0,79% | -1.39 | 8% | 15 | -772 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 187 | 61 / 126 | -2.133% | -3,70…-0,56% | -2.66 | <1% | 56 | -3546 USD, -442 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -16.952% | – | – | – | 0 | -339 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.201% | -9,36…+0,95% | -1.6 | 5% | 2 | -336 USD |
| H5 powrót do średniej · trend spadkowy | 57 | 11 / 46 | -4.453% | -6,60…-2,30% | -4.06 | <1% | 11 | -2020 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 42 | 0 / 42 | -5.408% | -7,20…-3,61% | -5.9 | <1% | 0 | -2030 USD, -75 EUR, -166 PLN |
| koszty | 65 | 0 / 65 | -1.702% | -2,28…-1,12% | -5.77 | <1% | 0 | -1009 USD, -97 EUR |
| stop | 225 | 0 / 225 | -8.792% | -10,38…-7,21% | -10.88 | <1% | 0 | -14573 USD, -5208 PLN |
| sygnał | 12 | 0 / 12 | -6.759% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -194 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 18 | +0.562 pkt % | 1.1 | nie |
| H1 przecięcie średnich | kupno | 7 | +0.149 pkt % | 0.27 | nie |
| H1 przecięcie średnich | opcja | 18 | +7.047 pkt % | 1.27 | nie |
| H2 RSI odbicie | CFD | 8 | -0.303 pkt % | -3.24 | nie |
| H2 RSI odbicie | kupno | 6 | -0.378 pkt % | -3.53 | nie |
| H2 RSI odbicie | opcja | 8 | -4.141 pkt % | -3.51 | nie |
| H3 wybicie 20 świec | CFD | 39 | +0.145 pkt % | 0.74 | nie |
| H3 wybicie 20 świec | kupno | 17 | -0.201 pkt % | -0.92 | nie |
| H3 wybicie 20 świec | opcja | 39 | +0.663 pkt % | 0.29 | nie |
| H4 kup i sprzedaj naraz | CFD | 63 | +0.487 pkt % | 2.32 | tak |
| H4 kup i sprzedaj naraz | kupno | 29 | +0.150 pkt % | 0.5 | nie |
| H4 kup i sprzedaj naraz | opcja | 63 | +5.757 pkt % | 2.55 | tak |
| H5 powrót do średniej | CFD | 22 | +0.049 pkt % | 0.19 | nie |
| H5 powrót do średniej | kupno | 16 | -0.133 pkt % | -0.42 | nie |
| H5 powrót do średniej | opcja | 22 | +0.662 pkt % | 0.25 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 48983.9688 | -1.97% (-20 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48983.9688 | -2.15% (-21 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48983.9688 | +1.39% (+14 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1575.78 | -0.96% (-10 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1575.78 | -1.14% (-11 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1575.78 | +0.38% (+4 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.08 | -2.19% (-22 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.08 | -2.37% (-24 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.08 | +1.61% (+16 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7668 | -6.49% (-65 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7668 | -6.67% (-67 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7668 | +5.91% (+59 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 462.57 | -1.18% (-12 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 462.57 | -1.36% (-14 USD) |
| BNB-USD | CFD | spadek | 467.17 | 462.57 | +0.60% (+6 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0475 | -5.63% (-56 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0475 | -5.81% (-58 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0475 | +5.05% (+51 USD) |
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
- Suma długich w USD: -240
- Suma długich w EUR: -6
- Suma długich w PLN: -7

To nie jest porada inwestycyjna.