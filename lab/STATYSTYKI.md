# Laboratorium na papierze: stan na 2026-12-28 20:00 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 460, na zysk: 146, na stratę: 314; pozycji, które były na minusie i zamknęły się na plusie: 134.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 56 | 17 / 39 | -1.463% | -4,21…+1,28% | -1.05 | 15% | 17 | -626 USD, -193 PLN |
| H2 RSI odbicie | 27 | 6 / 21 | -8.307% | -15,28…-1,33% | -2.33 | <1% | 6 | -839 USD, -1404 PLN |
| H3 wybicie 20 świec | 101 | 39 / 62 | +0.506% | -3,17…+4,18% | 0.27 | 61% | 36 | -1567 USD, -172 EUR, +2250 PLN |
| H4 kup i sprzedaj naraz | 207 | 69 / 138 | -0.832% | -4,61…+2,95% | -0.43 | 33% | 60 | -3708 USD, +1986 PLN |
| H5 powrót do średniej | 69 | 15 / 54 | -5.290% | -8,35…-2,23% | -3.39 | <1% | 15 | -2242 USD, -1409 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 182 | 70 / 112 | -0.235% | -0,41…-0,06% | -2.59 | <1% | 65 | -326 USD, -2 EUR, -99 PLN |
| kupno | 96 | 14 / 82 | -1.464% | -1,68…-1,25% | -13.24 | <1% | 11 | -1408 USD, -35 EUR, +37 PLN |
| opcja | 182 | 62 / 120 | -3.347% | -8,43…+1,74% | -1.29 | 10% | 58 | -7248 USD, -135 EUR, +1292 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 3 | 0 / 3 | -0.165% | -0,23…-0,10% | -5.39 | <1% | 0 | -5 EUR |
| ETF USA | 1 | 0 / 1 | -0.592% | – | – | – | 0 | -6 USD |
| krypto | 84 | 24 / 60 | -0.657% | -0,86…-0,45% | -6.32 | <1% | 7 | -552 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| ETF USA | 3 | 0 / 3 | -8.525% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| GPW | 52 | 21 / 31 | +2.366% | -14,22…+18,96% | 0.28 | 61% | 12 | +1230 PLN |
| krypto | 396 | 125 / 271 | -2.204% | -3,09…-1,32% | -4.89 | <1% | 122 | -8726 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 86 | 43 / 43 | +0.197% | -0,08…+0,47% | 1.39 | 92% | 41 | +321 USD, -152 PLN |
| CFD · wzrost | 96 | 27 / 69 | -0.621% | -0,82…-0,42% | -6.13 | <1% | 24 | -646 USD, -2 EUR, +53 PLN |
| kupno · wzrost | 96 | 14 / 82 | -1.464% | -1,68…-1,25% | -13.24 | <1% | 11 | -1408 USD, -35 EUR, +37 PLN |
| opcja · spadek | 86 | 38 / 48 | -3.962% | -8,71…+0,79% | -1.64 | 5% | 37 | +1858 USD, -5265 PLN |
| opcja · wzrost | 96 | 24 / 72 | -2.795% | -11,48…+5,89% | -0.63 | 26% | 21 | -9106 USD, -135 EUR, +6558 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.662% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie · GPW | 6 | 0 / 6 | -23.392% | -50,42…+3,64% | -1.7 | 4% | 0 | -1404 PLN |
| H2 RSI odbicie · krypto | 21 | 6 / 15 | -3.997% | -7,61…-0,39% | -2.17 | 2% | 6 | -839 USD |
| H3 wybicie 20 świec · ETF Europa | 9 | 0 / 9 | -1.911% | -3,36…-0,46% | -2.59 | <1% | 0 | -172 EUR |
| H3 wybicie 20 świec · GPW | 15 | 12 / 3 | +15.001% | -7,49…+37,49% | 1.31 | 90% | 9 | +2250 PLN |
| H3 wybicie 20 świec · krypto | 77 | 27 / 50 | -2.035% | -3,67…-0,40% | -2.44 | <1% | 27 | -1567 USD |
| H4 kup i sprzedaj naraz · ETF USA | 3 | 0 / 3 | -8.525% | -23,14…+6,09% | -1.14 | 13% | 0 | -256 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.633% | -23,88…+41,15% | 0.52 | 70% | 3 | +1986 PLN |
| H4 kup i sprzedaj naraz · krypto | 181 | 60 / 121 | -1.907% | -3,31…-0,50% | -2.66 | <1% | 57 | -3452 USD |
| H5 powrót do średniej · GPW | 6 | 0 / 6 | -23.477% | -50,51…+3,56% | -1.7 | 4% | 0 | -1409 PLN |
| H5 powrót do średniej · krypto | 63 | 15 / 48 | -3.558% | -5,42…-1,69% | -3.74 | <1% | 15 | -2242 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 12 | 6 / 6 | +22.647% | -48,15…+93,44% | 0.63 | 74% | 3 | +2718 PLN |
| panika | 80 | 23 / 57 | -2.561% | -4,38…-0,74% | -2.76 | <1% | 22 | -1711 USD, -172 EUR, -166 PLN |
| trend spadkowy | 366 | 117 / 249 | -2.250% | -3,28…-1,22% | -4.26 | <1% | 109 | -7271 USD, -964 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.873% | -7,99…+4,24% | -0.6 | 27% | 5 | -225 USD |
| H1 przecięcie średnich · trend spadkowy | 44 | 12 / 32 | -1.351% | -4,45…+1,75% | -0.85 | 20% | 12 | -401 USD, -193 PLN |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.706% | -18,76…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 22 | 6 / 16 | -5.095% | -9,22…-0,97% | -2.42 | <1% | 6 | -608 USD, -513 PLN |
| H3 wybicie 20 świec · boczny | 3 | 3 / 0 | +57.030% | -53,96…+168,02% | 1.01 | 84% | 3 | +1711 PLN |
| H3 wybicie 20 świec · panika | 22 | 3 / 19 | -2.661% | -5,03…-0,29% | -2.2 | 1% | 3 | -248 USD, -172 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 76 | 33 / 43 | -0.809% | -2,75…+1,14% | -0.81 | 21% | 30 | -1320 USD, +705 PLN |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 35 | 13 / 22 | -1.921% | -4,91…+1,07% | -1.26 | 10% | 12 | -672 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 165 | 53 / 112 | -2.110% | -3,80…-0,42% | -2.44 | <1% | 48 | -3035 USD, -445 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.849% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.191% | -9,35…+0,97% | -1.59 | 6% | 2 | -335 USD |
| H5 powrót do średniej · trend spadkowy | 59 | 13 / 46 | -4.109% | -6,24…-1,97% | -3.77 | <1% | 13 | -1907 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 30 | 0 / 30 | -5.255% | -7,24…-3,27% | -5.18 | <1% | 0 | -1336 USD, -75 EUR, -166 PLN |
| koszty | 53 | 0 / 53 | -1.772% | -2,44…-1,11% | -5.22 | <1% | 0 | -842 USD, -97 EUR |
| stop | 219 | 0 / 219 | -8.647% | -10,26…-7,04% | -10.52 | <1% | 0 | -13713 USD, -5224 PLN |
| sygnał | 12 | 0 / 12 | -5.806% | -9,72…-1,89% | -2.9 | <1% | 0 | -504 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 19 | +0.039 pkt % | 0.11 | nie |
| H1 przecięcie średnich | kupno | 9 | +0.363 pkt % | 0.9 | nie |
| H1 przecięcie średnich | opcja | 19 | +1.032 pkt % | 0.29 | nie |
| H2 RSI odbicie | CFD | 7 | -0.270 pkt % | -2.85 | nie |
| H2 RSI odbicie | kupno | 5 | -0.347 pkt % | -3.01 | nie |
| H2 RSI odbicie | opcja | 7 | -3.772 pkt % | -2.89 | nie |
| H3 wybicie 20 świec | CFD | 33 | +0.202 pkt % | 0.87 | nie |
| H3 wybicie 20 świec | kupno | 12 | -0.377 pkt % | -1.82 | nie |
| H3 wybicie 20 świec | opcja | 33 | +1.165 pkt % | 0.43 | nie |
| H4 kup i sprzedaj naraz | CFD | 58 | +0.442 pkt % | 2.37 | tak |
| H4 kup i sprzedaj naraz | kupno | 30 | +0.246 pkt % | 1.02 | nie |
| H4 kup i sprzedaj naraz | opcja | 58 | +5.413 pkt % | 2.76 | tak |
| H5 powrót do średniej | CFD | 24 | +0.284 pkt % | 1.09 | nie |
| H5 powrót do średniej | kupno | 15 | +0.012 pkt % | 0.04 | nie |
| H5 powrót do średniej | opcja | 24 | +3.178 pkt % | 1.16 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48540.2812 | -2.85% (-28 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48540.2812 | -3.02% (-30 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48540.2812 | +2.28% (+23 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1547.73 | -2.71% (-27 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1547.73 | -2.88% (-29 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1547.73 | +2.14% (+21 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.17 | -3.67% (-37 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.17 | -3.84% (-38 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.17 | +3.10% (+31 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7621 | -7.06% (-71 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7621 | -7.23% (-72 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7621 | +6.49% (+65 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 458.38 | -2.14% (-21 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 458.38 | -2.31% (-23 USD) |
| BNB-USD | CFD | spadek | 467.44 | 458.38 | +1.57% (+16 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0469 | -6.83% (-68 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0469 | -7.00% (-70 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0469 | +6.26% (+63 USD) |
| AAPL | kupno | wzrost | 346.89 | 344.73 | -0.72% (-7 USD) |
| AAPL | CFD | wzrost | 346.89 | 344.73 | -0.73% (-7 USD) |
| AAPL | CFD | spadek | 346.89 | 344.73 | +0.52% (+5 USD) |
| MSFT | kupno | wzrost | 465.9225 | 464.9901 | -0.30% (-3 USD) |
| MSFT | CFD | wzrost | 465.9225 | 464.9901 | -0.30% (-3 USD) |
| MSFT | CFD | spadek | 465.9225 | 464.9901 | +0.10% (+1 USD) |
| NVDA | kupno | wzrost | 137.878 | 140.988 | +2.16% (+22 USD) |
| NVDA | CFD | wzrost | 137.878 | 140.988 | +2.15% (+22 USD) |
| NVDA | CFD | spadek | 137.878 | 140.988 | -2.36% (-24 USD) |
| AMZN | kupno | wzrost | 272.18 | 274.175 | +0.63% (+6 USD) |
| AMZN | CFD | wzrost | 272.18 | 274.175 | +0.63% (+6 USD) |
| AMZN | CFD | spadek | 272.18 | 274.175 | -0.84% (-8 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.12 | -1.33% (-13 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.12 | -1.34% (-13 USD) |
| TSLA | CFD | spadek | 388.907 | 384.12 | +1.13% (+11 USD) |
| META | kupno | wzrost | 726.67 | 730.53 | +0.43% (+4 USD) |
| META | CFD | wzrost | 726.67 | 730.53 | +0.43% (+4 USD) |
| META | CFD | spadek | 726.67 | 730.53 | -0.64% (-6 USD) |
| JPM | kupno | wzrost | 310.37 | 311.4566 | +0.25% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.4566 | +0.25% (+2 USD) |
| JPM | CFD | spadek | 310.37 | 311.4566 | -0.45% (-5 USD) |
| XOM | kupno | wzrost | 161.3 | 161.1 | -0.22% (-2 USD) |
| XOM | CFD | wzrost | 161.3 | 161.1 | -0.23% (-2 USD) |
| XOM | CFD | spadek | 161.3 | 161.1 | +0.02% (+0 USD) |
| SPY | kupno | wzrost | 736.55 | 738.71 | +0.19% (+2 USD) |
| SPY | CFD | wzrost | 736.55 | 738.71 | +0.23% (+2 USD) |
| SPY | CFD | spadek | 736.55 | 738.71 | -0.36% (-4 USD) |
| QQQ | kupno | wzrost | 676.042 | 678.0201 | +0.19% (+2 USD) |
| QQQ | CFD | wzrost | 676.042 | 678.0201 | +0.23% (+2 USD) |
| QQQ | CFD | spadek | 676.042 | 678.0201 | -0.36% (-4 USD) |
| IWM | kupno | wzrost | 267.23 | 267.33 | -0.06% (-1 USD) |
| IWM | CFD | wzrost | 267.23 | 267.33 | -0.03% (-0 USD) |
| IWM | CFD | spadek | 267.23 | 267.33 | -0.10% (-1 USD) |
| GLD | kupno | wzrost | 328.95 | 328.5801 | -0.21% (-2 USD) |
| GLD | CFD | wzrost | 328.95 | 328.5801 | -0.18% (-2 USD) |
| GLD | CFD | spadek | 328.95 | 328.5801 | +0.05% (+0 USD) |
| TLT | kupno | wzrost | 79.748 | 79.6761 | -0.19% (-2 USD) |
| TLT | CFD | wzrost | 79.748 | 79.6761 | -0.15% (-2 USD) |
| TLT | CFD | spadek | 79.748 | 79.6761 | +0.03% (+0 USD) |
| EEM | kupno | wzrost | 56.26 | 56.665 | +0.62% (+6 USD) |
| EEM | CFD | wzrost | 56.26 | 56.665 | +0.66% (+7 USD) |
| EEM | CFD | spadek | 56.26 | 56.665 | -0.78% (-8 USD) |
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
- Suma długich w USD: -307
- Suma długich w EUR: -6
- Suma długich w PLN: -7

To nie jest porada inwestycyjna.