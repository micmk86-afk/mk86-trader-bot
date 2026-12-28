# Laboratorium na papierze: stan na 2026-12-28 14:37 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 416, na zysk: 130, na stratę: 286; pozycji, które były na minusie i zamknęły się na plusie: 121.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 56 | 17 / 39 | -1.463% | -4,21…+1,28% | -1.05 | 15% | 17 | -626 USD, -193 PLN |
| H2 RSI odbicie | 17 | 1 / 16 | -7.206% | -11,35…-3,07% | -3.41 | <1% | 1 | -1005 USD, -220 PLN |
| H3 wybicie 20 świec | 81 | 28 / 53 | -1.778% | -3,65…+0,09% | -1.86 | 3% | 28 | -1579 USD, +139 PLN |
| H4 kup i sprzedaj naraz | 201 | 69 / 132 | -0.614% | -4,50…+3,27% | -0.31 | 38% | 60 | -3218 USD, +1983 PLN |
| H5 powrót do średniej | 61 | 15 / 46 | -3.868% | -5,92…-1,82% | -3.7 | <1% | 15 | -1843 USD, -517 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 166 | 64 / 102 | -0.235% | -0,43…-0,04% | -2.41 | <1% | 60 | -303 USD, -87 PLN |
| kupno | 84 | 10 / 74 | -1.554% | -1,78…-1,33% | -13.38 | <1% | 8 | -1328 USD, +23 PLN |
| opcja | 166 | 56 / 110 | -3.243% | -8,20…+1,71% | -1.28 | 10% | 53 | -6639 USD, +1257 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 79 | 22 / 57 | -0.681% | -0,89…-0,47% | -6.48 | <1% | 6 | -538 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| GPW | 37 | 12 / 25 | +3.223% | -17,18…+23,62% | 0.31 | 62% | 6 | +1193 PLN |
| krypto | 379 | 118 / 261 | -2.182% | -3,09…-1,28% | -4.72 | <1% | 115 | -8270 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 82 | 42 / 40 | +0.243% | -0,04…+0,53% | 1.67 | 95% | 40 | +318 USD, -119 PLN |
| CFD · wzrost | 84 | 22 / 62 | -0.701% | -0,91…-0,49% | -6.47 | <1% | 20 | -621 USD, +32 PLN |
| kupno · wzrost | 84 | 10 / 74 | -1.554% | -1,78…-1,33% | -13.38 | <1% | 8 | -1328 USD, +23 PLN |
| opcja · spadek | 82 | 37 / 45 | -1.678% | -5,68…+2,32% | -0.82 | 21% | 36 | +1846 USD, -3222 PLN |
| opcja · wzrost | 84 | 19 / 65 | -4.770% | -13,76…+4,22% | -1.04 | 15% | 17 | -8485 USD, +4478 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.663% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie · GPW | 2 | 0 / 2 | -11.017% | – | – | – | 0 | -220 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.698% | -10,93…-2,47% | -3.11 | <1% | 1 | -1005 USD |
| H3 wybicie 20 świec · GPW | 6 | 3 / 3 | +2.324% | -12,54…+17,19% | 0.31 | 62% | 3 | +139 PLN |
| H3 wybicie 20 świec · krypto | 75 | 25 / 50 | -2.106% | -3,78…-0,43% | -2.46 | <1% | 25 | -1579 USD |
| H4 kup i sprzedaj naraz · GPW | 23 | 9 / 14 | +8.623% | -23,89…+41,13% | 0.52 | 70% | 3 | +1983 PLN |
| H4 kup i sprzedaj naraz · krypto | 178 | 60 / 118 | -1.808% | -3,22…-0,40% | -2.51 | <1% | 57 | -3218 USD |
| H5 powrót do średniej · GPW | 4 | 0 / 4 | -12.915% | -26,55…+0,72% | -1.86 | 3% | 0 | -517 PLN |
| H5 powrót do średniej · krypto | 57 | 15 / 42 | -3.233% | -5,15…-1,31% | -3.3 | <1% | 15 | -1843 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| panika | 71 | 23 / 48 | -2.751% | -4,83…-0,67% | -2.59 | <1% | 22 | -1711 USD, -242 PLN |
| trend spadkowy | 338 | 104 / 234 | -2.235% | -3,31…-1,16% | -4.07 | <1% | 99 | -6559 USD, -996 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.859% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.873% | -7,99…+4,24% | -0.6 | 27% | 5 | -225 USD |
| H1 przecięcie średnich · trend spadkowy | 44 | 12 / 32 | -1.351% | -4,45…+1,75% | -0.85 | 20% | 12 | -401 USD, -193 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.704% | -18,76…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 14 | 1 / 13 | -7.099% | -11,74…-2,46% | -3.0 | <1% | 1 | -774 USD, -220 PLN |
| H3 wybicie 20 świec · panika | 13 | 3 / 10 | -3.767% | -8,26…+0,72% | -1.64 | 5% | 3 | -248 USD, -242 PLN |
| H3 wybicie 20 świec · trend spadkowy | 68 | 25 / 43 | -1.397% | -3,45…+0,66% | -1.33 | 9% | 25 | -1332 USD, +382 PLN |
| H4 kup i sprzedaj naraz · boczny | 5 | 3 / 2 | +55.762% | -94,99…+206,51% | 0.72 | 76% | 0 | +2788 PLN |
| H4 kup i sprzedaj naraz · panika | 35 | 13 / 22 | -1.921% | -4,91…+1,07% | -1.26 | 10% | 12 | -672 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 159 | 53 / 106 | -1.882% | -3,60…-0,16% | -2.15 | 2% | 48 | -2546 USD, -448 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.859% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.191% | -9,35…+0,97% | -1.59 | 6% | 2 | -335 USD |
| H5 powrót do średniej · trend spadkowy | 53 | 13 / 40 | -3.819% | -6,06…-1,58% | -3.34 | <1% | 13 | -1507 USD, -517 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 21 | 0 / 21 | -5.798% | -8,24…-3,35% | -4.64 | <1% | 0 | -1218 USD |
| koszty | 46 | 0 / 46 | -1.831% | -2,57…-1,09% | -4.83 | <1% | 0 | -842 USD |
| stop | 207 | 0 / 207 | -7.888% | -9,18…-6,60% | -12.01 | <1% | 0 | -12939 USD, -3390 PLN |
| sygnał | 12 | 0 / 12 | -5.807% | -9,72…-1,89% | -2.9 | <1% | 0 | -504 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 18 | +0.553 pkt % | 1.61 | nie |
| H1 przecięcie średnich | kupno | 5 | +0.353 pkt % | 1.19 | nie |
| H1 przecięcie średnich | opcja | 18 | +6.396 pkt % | 1.54 | nie |
| H2 RSI odbicie | CFD | 6 | +0.012 pkt % | 0.05 | nie |
| H2 RSI odbicie | kupno | 5 | +0.004 pkt % | 0.01 | nie |
| H2 RSI odbicie | opcja | 6 | -0.392 pkt % | -0.16 | nie |
| H3 wybicie 20 świec | CFD | 27 | +0.263 pkt % | 1.05 | nie |
| H3 wybicie 20 świec | kupno | 11 | -0.028 pkt % | -0.12 | nie |
| H3 wybicie 20 świec | opcja | 27 | +2.827 pkt % | 1.05 | nie |
| H4 kup i sprzedaj naraz | CFD | 66 | +0.231 pkt % | 1.24 | nie |
| H4 kup i sprzedaj naraz | kupno | 36 | -0.073 pkt % | -0.34 | nie |
| H4 kup i sprzedaj naraz | opcja | 66 | +3.342 pkt % | 1.67 | nie |
| H5 powrót do średniej | CFD | 20 | +0.141 pkt % | 0.45 | nie |
| H5 powrót do średniej | kupno | 13 | +0.043 pkt % | 0.1 | nie |
| H5 powrót do średniej | opcja | 20 | +0.875 pkt % | 0.26 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48575.0117 | -2.78% (-28 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48575.0117 | -2.94% (-29 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48575.0117 | +2.21% (+22 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1541.8101 | -3.09% (-31 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1541.8101 | -3.25% (-33 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1541.8101 | +2.52% (+25 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.04 | -3.89% (-39 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.04 | -4.05% (-40 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.04 | +3.32% (+33 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7658 | -6.60% (-66 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7658 | -6.77% (-68 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7658 | +6.04% (+60 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 458.02 | -2.22% (-22 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 458.02 | -2.38% (-24 USD) |
| BNB-USD | CFD | spadek | 467.44 | 458.02 | +1.65% (+17 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0471 | -6.43% (-64 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0471 | -6.59% (-66 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0471 | +5.87% (+59 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.4 | -0.00% (-0 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.4 | +0.09% (+1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.4 | -0.30% (-3 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.21 | -0.08% (-1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.21 | +0.02% (+0 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.21 | -0.23% (-2 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 749.5 | -0.07% (-1 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 749.5 | +0.02% (+0 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 749.5 | -0.23% (-2 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 107.2 | +1.70% (+17 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 107.2 | +1.89% (+19 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 107.2 | -2.30% (-23 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 128.42 | +2.12% (+21 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 128.42 | +2.32% (+23 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 128.42 | -2.73% (-27 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.4 | +0.78% (+8 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.4 | +0.98% (+10 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.4 | -1.39% (-14 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 237.55 | +0.26% (+3 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 237.55 | +0.45% (+5 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 237.55 | -0.86% (-9 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 308.3 | -0.76% (-8 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 308.3 | -0.56% (-6 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 308.3 | +0.15% (+2 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.78 | -1.22% (-12 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.78 | -1.03% (-10 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.78 | +0.62% (+6 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32260.0 | -0.95% (-10 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32260.0 | -0.76% (-8 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32260.0 | +0.35% (+4 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.49 | +0.00% (+0 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.49 | +0.20% (+2 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.49 | -0.61% (-6 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.54 | +0.66% (+7 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.54 | +0.86% (+9 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.54 | -1.27% (-13 PLN) |
- Suma długich w USD: -294
- Suma długich w EUR: -8
- Suma długich w PLN: -11

To nie jest porada inwestycyjna.