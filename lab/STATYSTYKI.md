# Laboratorium na papierze: stan na 2026-12-28 22:58 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 473, na zysk: 146, na stratę: 327; pozycji, które były na minusie i zamknęły się na plusie: 134.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 55 | 17 / 38 | -1.784% | -4,67…+1,10% | -1.21 | 11% | 17 | -788 USD, -193 PLN |
| H2 RSI odbicie | 27 | 6 / 21 | -8.307% | -15,28…-1,33% | -2.33 | <1% | 6 | -839 USD, -1404 PLN |
| H3 wybicie 20 świec | 111 | 41 / 70 | +0.078% | -3,30…+3,46% | 0.05 | 52% | 38 | -1991 USD, -172 EUR, +2250 PLN |
| H4 kup i sprzedaj naraz | 213 | 69 / 144 | -1.078% | -4,76…+2,61% | -0.57 | 28% | 60 | -4281 USD, +1986 PLN |
| H5 powrót do średniej | 67 | 13 / 54 | -5.618% | -8,73…-2,51% | -3.54 | <1% | 13 | -2355 USD, -1409 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 188 | 70 / 118 | -0.265% | -0,44…-0,09% | -3.01 | <1% | 65 | -396 USD, -2 EUR, -99 PLN |
| kupno | 97 | 14 / 83 | -1.450% | -1,67…-1,24% | -13.24 | <1% | 11 | -1409 USD, -35 EUR, +37 PLN |
| opcja | 188 | 62 / 126 | -3.879% | -8,82…+1,06% | -1.54 | 6% | 58 | -8450 USD, -135 EUR, +1292 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| akcje USA | 3 | 1 / 2 | -0.121% | -0,64…+0,39% | -0.46 | 32% | 0 | -4 USD |
| krypto | 82 | 24 / 58 | -0.658% | -0,87…-0,45% | -6.2 | <1% | 7 | -539 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| ETF USA | 7 | 0 / 7 | -7.950% | -15,53…-0,37% | -2.06 | 2% | 0 | -557 USD |
| GPW | 52 | 21 / 31 | +2.366% | -14,22…+18,96% | 0.28 | 61% | 12 | +1230 PLN |
| akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| krypto | 394 | 123 / 271 | -2.357% | -3,25…-1,47% | -5.18 | <1% | 120 | -9285 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 91 | 42 / 49 | +0.097% | -0,17…+0,37% | 0.7 | 76% | 40 | +240 USD, -152 PLN |
| CFD · wzrost | 97 | 28 / 69 | -0.603% | -0,80…-0,41% | -6.0 | <1% | 25 | -636 USD, -2 EUR, +53 PLN |
| kupno · wzrost | 97 | 14 / 83 | -1.450% | -1,67…-1,24% | -13.24 | <1% | 11 | -1409 USD, -35 EUR, +37 PLN |
| opcja · spadek | 91 | 37 / 54 | -5.094% | -9,62…-0,57% | -2.21 | 1% | 36 | +630 USD, -5265 PLN |
| opcja · wzrost | 97 | 25 / 72 | -2.740% | -11,34…+5,86% | -0.62 | 27% | 22 | -9080 USD, -135 EUR, +6558 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · ETF USA | 2 | 0 / 2 | -11.078% | – | – | – | 0 | -222 USD |
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.662% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 51 | 17 / 34 | -1.110% | -4,06…+1,84% | -0.74 | 23% | 17 | -566 USD |
| H2 RSI odbicie · GPW | 6 | 0 / 6 | -23.392% | -50,42…+3,64% | -1.7 | 4% | 0 | -1404 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -3.998% | -7,61…-0,38% | -2.17 | 2% | 6 | -839 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · ETF USA | 2 | 0 / 2 | -3.961% | – | – | – | 0 | -79 USD |
| H3 wybicie 20 świec · GPW | 15 | 12 / 3 | +15.001% | -7,49…+37,49% | 1.31 | 90% | 9 | +2250 PLN |
| H3 wybicie 20 świec · akcje USA | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |
| H3 wybicie 20 świec · krypto | 74 | 27 / 47 | -2.025% | -3,68…-0,37% | -2.4 | <1% | 27 | -1498 USD |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.526% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.633% | -23,88…+41,15% | 0.52 | 70% | 3 | +1986 PLN |
| H4 kup i sprzedaj naraz · krypto | 187 | 60 / 127 | -2.153% | -3,54…-0,77% | -3.04 | <1% | 57 | -4026 USD |
| H5 powrót do średniej · GPW | 6 | 0 / 6 | -23.477% | -50,51…+3,56% | -1.7 | 4% | 0 | -1409 PLN |
| H5 powrót do średniej · krypto | 61 | 13 / 48 | -3.861% | -5,73…-1,99% | -4.05 | <1% | 13 | -2355 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 12 | 6 / 6 | +22.647% | -48,15…+93,44% | 0.63 | 74% | 3 | +2718 PLN |
| panika | 80 | 23 / 57 | -2.563% | -4,37…-0,76% | -2.78 | <1% | 22 | -1712 USD, -172 EUR, -166 PLN |
| trend spadkowy | 374 | 117 / 257 | -2.441% | -3,47…-1,41% | -4.66 | <1% | 109 | -8166 USD, -964 PLN |
| trend wzrostowy | 7 | 0 / 7 | -10.489% | -20,29…-0,69% | -2.1 | 2% | 0 | -377 USD, -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.885% | -7,97…+4,20% | -0.61 | 27% | 5 | -226 USD |
| H1 przecięcie średnich · trend spadkowy | 43 | 12 / 31 | -1.756% | -5,07…+1,56% | -1.04 | 15% | 12 | -562 USD, -193 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.693% | -18,73…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 22 | 6 / 16 | -5.098% | -9,23…-0,97% | -2.42 | <1% | 6 | -609 USD, -513 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 22 | 3 / 19 | -2.636% | -4,99…-0,29% | -2.2 | 1% | 3 | -242 USD, -172 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 81 | 35 / 46 | -0.823% | -2,67…+1,02% | -0.87 | 19% | 32 | -1372 USD, +705 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 5 | 0 / 5 | -7.545% | -15,81…+0,72% | -1.79 | 4% | 0 | -377 USD |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 35 | 13 / 22 | -1.934% | -4,91…+1,04% | -1.28 | 10% | 12 | -677 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 171 | 53 / 118 | -2.368% | -4,03…-0,71% | -2.79 | <1% | 48 | -3604 USD, -445 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.201% | -9,35…+0,95% | -1.6 | 5% | 2 | -336 USD |
| H5 powrót do średniej · trend spadkowy | 57 | 11 / 46 | -4.451% | -6,60…-2,30% | -4.06 | <1% | 11 | -2019 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 40 | 0 / 40 | -5.452% | -7,32…-3,59% | -5.73 | <1% | 0 | -1940 USD, -75 EUR, -166 PLN |
| koszty | 54 | 0 / 54 | -1.759% | -2,42…-1,10% | -5.25 | <1% | 0 | -853 USD, -97 EUR |
| stop | 221 | 0 / 221 | -8.781% | -10,39…-7,17% | -10.71 | <1% | 0 | -14182 USD, -5224 PLN |
| sygnał | 12 | 0 / 12 | -6.756% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 11 | 2 / 9 | -3.760% | -9,09…+1,57% | -1.38 | 8% | 2 | -414 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 18 | -0.018 pkt % | -0.05 | nie |
| H1 przecięcie średnich | kupno | 8 | +0.273 pkt % | 0.56 | nie |
| H1 przecięcie średnich | opcja | 18 | +0.170 pkt % | 0.05 | nie |
| H2 RSI odbicie | CFD | 6 | -0.281 pkt % | -2.48 | nie |
| H2 RSI odbicie | kupno | 4 | -0.382 pkt % | -2.63 | nie |
| H2 RSI odbicie | opcja | 6 | -4.139 pkt % | -2.74 | nie |
| H3 wybicie 20 świec | CFD | 33 | +0.046 pkt % | 0.22 | nie |
| H3 wybicie 20 świec | kupno | 13 | -0.410 pkt % | -2.2 | nie |
| H3 wybicie 20 świec | opcja | 33 | -0.489 pkt % | -0.19 | nie |
| H4 kup i sprzedaj naraz | CFD | 60 | +0.444 pkt % | 2.39 | tak |
| H4 kup i sprzedaj naraz | kupno | 29 | +0.276 pkt % | 1.11 | nie |
| H4 kup i sprzedaj naraz | opcja | 60 | +5.529 pkt % | 2.81 | tak |
| H5 powrót do średniej | CFD | 23 | +0.198 pkt % | 0.77 | nie |
| H5 powrót do średniej | kupno | 15 | +0.012 pkt % | 0.04 | nie |
| H5 powrót do średniej | opcja | 23 | +2.167 pkt % | 0.8 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 48589.7695 | -2.76% (-28 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48589.7695 | -2.93% (-29 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48589.7695 | +2.18% (+22 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1553.4399 | -2.37% (-24 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1553.4399 | -2.54% (-25 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1553.4399 | +1.79% (+18 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.16 | -3.69% (-37 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.16 | -3.86% (-39 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.16 | +3.12% (+31 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7644 | -6.79% (-68 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7644 | -6.96% (-70 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7644 | +6.21% (+62 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 459.91 | -1.75% (-18 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 459.91 | -1.93% (-19 USD) |
| BNB-USD | CFD | spadek | 467.17 | 459.91 | +1.18% (+12 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0469 | -6.87% (-69 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0469 | -7.04% (-70 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0469 | +6.29% (+63 USD) |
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
- Suma długich w USD: -297
- Suma długich w EUR: -6
- Suma długich w PLN: -7

To nie jest porada inwestycyjna.