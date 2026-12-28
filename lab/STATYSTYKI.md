# Laboratorium na papierze: stan na 2026-12-28 13:43 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 390, na zysk: 119, na stratę: 271; pozycji, które były na minusie i zamknęły się na plusie: 113.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 53 | 17 / 36 | -1.433% | -4,34…+1,47% | -0.97 | 17% | 17 | -566 USD, -193 PLN |
| H2 RSI odbicie | 17 | 1 / 16 | -7.213% | -11,36…-3,07% | -3.41 | <1% | 1 | -1006 USD, -220 PLN |
| H3 wybicie 20 świec | 68 | 25 / 43 | -1.873% | -3,62…-0,12% | -2.1 | 2% | 25 | -1274 USD |
| H4 kup i sprzedaj naraz | 193 | 63 / 130 | -0.974% | -4,98…+3,03% | -0.48 | 32% | 57 | -3058 USD, +1179 PLN |
| H5 powrót do średniej | 59 | 13 / 46 | -4.197% | -6,26…-2,13% | -3.99 | <1% | 13 | -1959 USD, -518 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 156 | 60 / 96 | -0.247% | -0,45…-0,05% | -2.44 | <1% | 57 | -277 USD, -108 PLN |
| kupno | 78 | 7 / 71 | -1.650% | -1,87…-1,43% | -14.87 | <1% | 6 | -1296 USD, +9 PLN |
| opcja | 156 | 52 / 104 | -3.810% | -8,99…+1,37% | -1.44 | 7% | 50 | -6290 USD, +347 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 77 | 22 / 55 | -0.683% | -0,89…-0,47% | -6.35 | <1% | 6 | -526 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| GPW | 25 | 3 / 22 | +0.988% | -28,95…+30,93% | 0.06 | 52% | 0 | +247 PLN |
| krypto | 365 | 116 / 249 | -2.154% | -3,08…-1,22% | -4.54 | <1% | 113 | -7862 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 78 | 41 / 37 | +0.271% | -0,02…+0,56% | 1.81 | 96% | 39 | +331 USD, -119 PLN |
| CFD · wzrost | 78 | 19 / 59 | -0.765% | -0,98…-0,55% | -7.06 | <1% | 18 | -607 USD, +11 PLN |
| kupno · wzrost | 78 | 7 / 71 | -1.650% | -1,87…-1,43% | -14.87 | <1% | 6 | -1296 USD, +9 PLN |
| opcja · spadek | 78 | 36 / 42 | -1.535% | -5,70…+2,63% | -0.72 | 24% | 35 | +2027 USD, -3225 PLN |
| opcja · wzrost | 78 | 16 / 62 | -6.084% | -15,58…+3,41% | -1.26 | 10% | 15 | -8317 USD, +3571 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.671% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 51 | 17 / 34 | -1.110% | -4,06…+1,84% | -0.74 | 23% | 17 | -566 USD |
| H2 RSI odbicie · GPW | 2 | 0 / 2 | -11.024% | – | – | – | 0 | -220 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.704% | -10,94…-2,47% | -3.1 | <1% | 1 | -1006 USD |
| H3 wybicie 20 świec · krypto | 68 | 25 / 43 | -1.873% | -3,62…-0,12% | -2.1 | 2% | 25 | -1274 USD |
| H4 kup i sprzedaj naraz · GPW | 17 | 3 / 14 | +6.932% | -37,08…+50,95% | 0.31 | 62% | 0 | +1179 PLN |
| H4 kup i sprzedaj naraz · krypto | 176 | 60 / 116 | -1.737% | -3,16…-0,32% | -2.4 | <1% | 57 | -3058 USD |
| H5 powrót do średniej · GPW | 4 | 0 / 4 | -12.941% | -26,61…+0,73% | -1.85 | 3% | 0 | -518 PLN |
| H5 powrót do średniej · krypto | 55 | 13 / 42 | -3.562% | -5,49…-1,63% | -3.62 | <1% | 13 | -1959 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| panika | 66 | 23 / 43 | -2.354% | -4,47…-0,23% | -2.18 | 1% | 22 | -1554 USD |
| trend spadkowy | 317 | 93 / 224 | -2.679% | -3,73…-1,62% | -4.98 | <1% | 91 | -6309 USD, -2184 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.857% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.885% | -7,97…+4,20% | -0.61 | 27% | 5 | -226 USD |
| H1 przecięcie średnich · trend spadkowy | 41 | 12 / 29 | -1.301% | -4,65…+2,04% | -0.76 | 22% | 12 | -340 USD, -193 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.694% | -18,73…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 14 | 1 / 13 | -7.110% | -11,76…-2,46% | -2.99 | <1% | 1 | -775 USD, -220 PLN |
| H3 wybicie 20 świec · panika | 10 | 3 / 7 | -2.421% | -6,87…+2,03% | -1.07 | 14% | 3 | -242 USD |
| H3 wybicie 20 świec · trend spadkowy | 58 | 22 / 36 | -1.779% | -3,69…+0,14% | -1.82 | 3% | 22 | -1032 USD |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 33 | 13 / 20 | -1.571% | -4,63…+1,49% | -1.01 | 16% | 12 | -519 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 153 | 47 / 106 | -2.478% | -4,11…-0,85% | -2.98 | <1% | 45 | -2539 USD, -1252 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.857% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.201% | -9,36…+0,95% | -1.6 | 5% | 2 | -336 USD |
| H5 powrót do średniej · trend spadkowy | 51 | 11 / 40 | -4.197% | -6,46…-1,93% | -3.63 | <1% | 11 | -1623 USD, -518 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.730% | -8,44…-3,02% | -4.15 | <1% | 0 | -974 USD |
| koszty | 46 | 0 / 46 | -1.840% | -2,58…-1,10% | -4.84 | <1% | 0 | -846 USD |
| stop | 196 | 0 / 196 | -7.964% | -9,30…-6,62% | -11.65 | <1% | 0 | -12458 USD, -3150 PLN |
| sygnał | 12 | 0 / 12 | -6.758% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 17 | +0.535 pkt % | 1.48 | nie |
| H1 przecięcie średnich | kupno | 4 | +0.220 pkt % | 0.82 | nie |
| H1 przecięcie średnich | opcja | 17 | +6.064 pkt % | 1.39 | nie |
| H2 RSI odbicie | CFD | 5 | +0.003 pkt % | 0.01 | nie |
| H2 RSI odbicie | kupno | 5 | +0.006 pkt % | 0.02 | nie |
| H2 RSI odbicie | opcja | 5 | -0.932 pkt % | -0.31 | nie |
| H3 wybicie 20 świec | CFD | 25 | +0.374 pkt % | 1.48 | nie |
| H3 wybicie 20 świec | kupno | 10 | -0.046 pkt % | -0.18 | nie |
| H3 wybicie 20 świec | opcja | 25 | +4.015 pkt % | 1.48 | nie |
| H4 kup i sprzedaj naraz | CFD | 65 | +0.265 pkt % | 1.42 | nie |
| H4 kup i sprzedaj naraz | kupno | 35 | -0.072 pkt % | -0.33 | nie |
| H4 kup i sprzedaj naraz | opcja | 65 | +3.601 pkt % | 1.79 | nie |
| H5 powrót do średniej | CFD | 19 | +0.111 pkt % | 0.33 | nie |
| H5 powrót do średniej | kupno | 14 | -0.089 pkt % | -0.21 | nie |
| H5 powrót do średniej | opcja | 19 | +0.785 pkt % | 0.23 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 48277.6211 | -3.38% (-34 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48277.6211 | -3.54% (-35 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48277.6211 | +2.82% (+28 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1533.79 | -3.60% (-36 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1533.79 | -3.77% (-38 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1533.79 | +3.04% (+30 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.79 | -4.29% (-43 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.79 | -4.46% (-45 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.79 | +3.73% (+37 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7654 | -6.66% (-67 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7654 | -6.83% (-68 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7654 | +6.10% (+61 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 456.1 | -2.57% (-26 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 456.1 | -2.73% (-27 USD) |
| BNB-USD | CFD | spadek | 467.17 | 456.1 | +2.01% (+20 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0471 | -6.47% (-65 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0471 | -6.63% (-66 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0471 | +5.91% (+59 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.14 | -0.15% (-2 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.14 | -0.06% (-1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.14 | -0.15% (-2 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.1 | -0.16% (-2 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.1 | -0.06% (-1 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.1 | -0.15% (-1 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 748.46 | -0.21% (-2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 748.46 | -0.12% (-1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 748.46 | -0.09% (-1 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 106.68 | +1.20% (+12 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 106.68 | +1.40% (+14 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 106.68 | -1.80% (-18 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 127.9 | +1.71% (+17 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 127.9 | +1.90% (+19 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 127.9 | -2.31% (-23 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.52 | +0.96% (+10 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.52 | +1.16% (+12 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.52 | -1.57% (-16 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 236.65 | -0.12% (-1 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 236.65 | +0.07% (+1 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 236.65 | -0.48% (-5 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 308.3 | -0.76% (-8 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 308.3 | -0.56% (-6 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 308.3 | +0.15% (+2 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.87 | -1.10% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.87 | -0.91% (-9 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.87 | +0.50% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32400.0 | -0.52% (-5 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32400.0 | -0.33% (-3 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32400.0 | -0.08% (-1 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.38 | -0.29% (-3 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.38 | -0.10% (-1 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.38 | -0.31% (-3 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.46 | +0.57% (+6 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.46 | +0.77% (+8 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.46 | -1.17% (-12 PLN) |
- Suma długich w USD: -313
- Suma długich w EUR: -12
- Suma długich w PLN: -20

To nie jest porada inwestycyjna.