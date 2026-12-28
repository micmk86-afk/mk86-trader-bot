# Laboratorium na papierze: stan na 2026-12-28 12:23 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 383, na zysk: 115, na stratę: 268; pozycji, które były na minusie i zamknęły się na plusie: 112.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 53 | 17 / 36 | -1.433% | -4,34…+1,47% | -0.97 | 17% | 17 | -566 USD, -193 PLN |
| H2 RSI odbicie | 17 | 1 / 16 | -7.212% | -11,36…-3,07% | -3.41 | <1% | 1 | -1005 USD, -222 PLN |
| H3 wybicie 20 świec | 64 | 24 / 40 | -1.914% | -3,77…-0,06% | -2.02 | 2% | 24 | -1225 USD |
| H4 kup i sprzedaj naraz | 190 | 60 / 130 | -2.880% | -4,53…-1,23% | -3.41 | <1% | 57 | -3059 USD, -2414 PLN |
| H5 powrót do średniej | 59 | 13 / 46 | -4.199% | -6,26…-2,13% | -3.99 | <1% | 13 | -1957 USD, -520 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 153 | 58 / 95 | -0.259% | -0,46…-0,06% | -2.52 | <1% | 56 | -277 USD, -119 PLN |
| kupno | 77 | 6 / 71 | -1.683% | -1,89…-1,47% | -15.66 | <1% | 6 | -1296 USD |
| opcja | 153 | 51 / 102 | -6.190% | -8,68…-3,69% | -4.86 | <1% | 50 | -6240 USD, -3230 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 77 | 22 / 55 | -0.683% | -0,89…-0,47% | -6.35 | <1% | 6 | -526 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| GPW | 22 | 0 / 22 | -15.222% | -23,06…-7,38% | -3.8 | <1% | 0 | -3349 PLN |
| krypto | 361 | 115 / 246 | -2.164% | -3,10…-1,22% | -4.51 | <1% | 112 | -7813 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 76 | 40 / 36 | +0.278% | -0,02…+0,58% | 1.81 | 96% | 38 | +331 USD, -119 PLN |
| CFD · wzrost | 77 | 18 / 59 | -0.789% | -1,00…-0,58% | -7.37 | <1% | 18 | -607 USD |
| kupno · wzrost | 77 | 6 / 71 | -1.683% | -1,89…-1,47% | -15.66 | <1% | 6 | -1296 USD |
| opcja · spadek | 76 | 36 / 40 | -1.526% | -5,80…+2,75% | -0.7 | 24% | 35 | +2070 USD, -3230 PLN |
| opcja · wzrost | 77 | 15 / 62 | -10.793% | -12,98…-8,61% | -9.68 | <1% | 15 | -8311 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.672% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 51 | 17 / 34 | -1.110% | -4,06…+1,84% | -0.74 | 23% | 17 | -566 USD |
| H2 RSI odbicie · GPW | 2 | 0 / 2 | -11.077% | – | – | – | 0 | -222 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.697% | -10,93…-2,47% | -3.1 | <1% | 1 | -1005 USD |
| H3 wybicie 20 świec · krypto | 64 | 24 / 40 | -1.914% | -3,77…-0,06% | -2.02 | 2% | 24 | -1225 USD |
| H4 kup i sprzedaj naraz · GPW | 14 | 0 / 14 | -17.241% | -28,75…-5,73% | -2.94 | <1% | 0 | -2414 PLN |
| H4 kup i sprzedaj naraz · krypto | 176 | 60 / 116 | -1.738% | -3,16…-0,32% | -2.4 | <1% | 57 | -3059 USD |
| H5 powrót do średniej · GPW | 4 | 0 / 4 | -13.004% | -26,75…+0,74% | -1.85 | 3% | 0 | -520 PLN |
| H5 powrót do średniej · krypto | 55 | 13 / 42 | -3.559% | -5,49…-1,63% | -3.62 | <1% | 13 | -1957 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 2 | 0 / 2 | -40.130% | – | – | – | 0 | -803 PLN |
| panika | 66 | 23 / 43 | -2.354% | -4,47…-0,23% | -2.18 | 1% | 22 | -1554 USD |
| trend spadkowy | 313 | 92 / 221 | -2.700% | -3,77…-1,63% | -4.96 | <1% | 90 | -6259 USD, -2191 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.785% | – | – | – | 0 | -356 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.885% | -7,97…+4,20% | -0.61 | 27% | 5 | -226 USD |
| H1 przecięcie średnich · trend spadkowy | 41 | 12 / 29 | -1.301% | -4,65…+2,04% | -0.76 | 22% | 12 | -340 USD, -193 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.686% | -18,71…+3,34% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 14 | 1 / 13 | -7.111% | -11,77…-2,46% | -2.99 | <1% | 1 | -774 USD, -222 PLN |
| H3 wybicie 20 świec · panika | 10 | 3 / 7 | -2.424% | -6,87…+2,02% | -1.07 | 14% | 3 | -242 USD |
| H3 wybicie 20 świec · trend spadkowy | 54 | 21 / 33 | -1.820% | -3,87…+0,23% | -1.74 | 4% | 21 | -983 USD |
| H4 kup i sprzedaj naraz · boczny | 2 | 0 / 2 | -40.130% | – | – | – | 0 | -803 PLN |
| H4 kup i sprzedaj naraz · panika | 33 | 13 / 20 | -1.572% | -4,63…+1,49% | -1.01 | 16% | 12 | -519 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 153 | 47 / 106 | -2.481% | -4,11…-0,85% | -2.99 | <1% | 45 | -2541 USD, -1255 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.785% | – | – | – | 0 | -356 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.198% | -9,35…+0,95% | -1.6 | 5% | 2 | -336 USD |
| H5 powrót do średniej · trend spadkowy | 51 | 11 / 40 | -4.200% | -6,47…-1,93% | -3.63 | <1% | 11 | -1622 USD, -520 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.730% | -8,44…-3,02% | -4.15 | <1% | 0 | -974 USD |
| koszty | 43 | 0 / 43 | -1.848% | -2,64…-1,06% | -4.59 | <1% | 0 | -795 USD |
| stop | 196 | 0 / 196 | -7.963% | -9,30…-6,62% | -11.65 | <1% | 0 | -12452 USD, -3155 PLN |
| sygnał | 12 | 0 / 12 | -6.758% | -10,86…-2,65% | -3.23 | <1% | 0 | -618 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 18 | +0.568 pkt % | 1.66 | nie |
| H1 przecięcie średnich | kupno | 5 | +0.404 pkt % | 1.46 | nie |
| H1 przecięcie średnich | opcja | 18 | +6.161 pkt % | 1.5 | nie |
| H2 RSI odbicie | CFD | 5 | +0.003 pkt % | 0.01 | nie |
| H2 RSI odbicie | kupno | 5 | +0.006 pkt % | 0.02 | nie |
| H2 RSI odbicie | opcja | 5 | -0.913 pkt % | -0.31 | nie |
| H3 wybicie 20 świec | CFD | 24 | +0.448 pkt % | 1.76 | nie |
| H3 wybicie 20 świec | kupno | 10 | -0.046 pkt % | -0.18 | nie |
| H3 wybicie 20 świec | opcja | 24 | +4.905 pkt % | 1.79 | nie |
| H4 kup i sprzedaj naraz | CFD | 65 | +0.265 pkt % | 1.42 | nie |
| H4 kup i sprzedaj naraz | kupno | 35 | -0.072 pkt % | -0.33 | nie |
| H4 kup i sprzedaj naraz | opcja | 65 | +3.600 pkt % | 1.79 | nie |
| H5 powrót do średniej | CFD | 20 | -0.021 pkt % | -0.06 | nie |
| H5 powrót do średniej | kupno | 14 | -0.089 pkt % | -0.21 | nie |
| H5 powrót do średniej | opcja | 20 | -0.486 pkt % | -0.14 | nie |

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
- H4 kup i sprzedaj naraz | opcja: **zaszkodził**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 48099.2617 | -3.74% (-37 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48099.2617 | -3.90% (-39 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48099.2617 | +3.18% (+32 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1527.09 | -4.02% (-40 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1527.09 | -4.19% (-42 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1527.09 | +3.46% (+35 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.48 | -4.80% (-48 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.48 | -4.96% (-50 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.48 | +4.24% (+42 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7647 | -6.75% (-68 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7647 | -6.91% (-69 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7647 | +6.19% (+62 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 454.38 | -2.94% (-29 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 454.38 | -3.10% (-31 USD) |
| BNB-USD | CFD | spadek | 467.17 | 454.38 | +2.38% (+24 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0469 | -6.81% (-68 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0469 | -6.97% (-70 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0469 | +6.25% (+62 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.1 | -0.18% (-2 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.1 | -0.08% (-1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.1 | -0.13% (-1 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.055 | -0.19% (-2 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.055 | -0.10% (-1 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.055 | -0.11% (-1 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 748.24 | -0.24% (-2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 748.24 | -0.15% (-1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 748.24 | -0.06% (-1 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 106.58 | +1.10% (+11 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 106.58 | +1.30% (+13 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 106.58 | -1.71% (-17 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 127.82 | +1.64% (+16 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 127.82 | +1.84% (+18 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 127.82 | -2.25% (-22 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.38 | +0.75% (+8 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.38 | +0.95% (+10 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.38 | -1.36% (-14 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 236.8 | -0.06% (-1 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 236.8 | +0.14% (+1 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 236.8 | -0.54% (-5 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 307.7 | -0.95% (-9 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 307.7 | -0.75% (-8 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 307.7 | +0.35% (+3 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.67 | -1.37% (-14 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.67 | -1.17% (-12 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.67 | +0.77% (+8 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32480.0 | -0.28% (-3 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32480.0 | -0.08% (-1 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32480.0 | -0.33% (-3 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.48 | -0.03% (-0 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.48 | +0.17% (+2 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.48 | -0.58% (-6 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.35 | +0.44% (+4 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.35 | +0.64% (+6 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.35 | -1.04% (-10 PLN) |
- Suma długich w USD: -334
- Suma długich w EUR: -12
- Suma długich w PLN: -24

To nie jest porada inwestycyjna.