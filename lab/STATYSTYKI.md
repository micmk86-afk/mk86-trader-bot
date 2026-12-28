# Laboratorium na papierze: stan na 2026-12-28 09:26 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 367, na zysk: 115, na stratę: 252; pozycji, które były na minusie i zamknęły się na plusie: 112.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie | 15 | 1 / 14 | -6.702% | -10,93…-2,47% | -3.1 | <1% | 1 | -1005 USD |
| H3 wybicie 20 świec | 65 | 22 / 43 | -2.207% | -4,03…-0,38% | -2.37 | <1% | 22 | -1435 USD |
| H4 kup i sprzedaj naraz | 176 | 60 / 116 | -1.738% | -3,16…-0,32% | -2.4 | <1% | 57 | -3059 USD |
| H5 powrót do średniej | 57 | 15 / 42 | -3.233% | -5,15…-1,31% | -3.3 | <1% | 15 | -1843 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 144 | 58 / 86 | -0.198% | -0,41…+0,01% | -1.84 | 3% | 56 | -286 USD |
| kupno | 79 | 6 / 73 | -1.681% | -1,89…-1,48% | -15.99 | <1% | 6 | -1328 USD |
| opcja | 144 | 51 / 93 | -4.412% | -6,72…-2,11% | -3.75 | <1% | 50 | -6354 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 79 | 22 / 57 | -0.681% | -0,89…-0,47% | -6.48 | <1% | 6 | -538 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 367 | 115 / 252 | -2.171% | -3,10…-1,24% | -4.59 | <1% | 112 | -7967 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 65 | 40 / 25 | +0.516% | +0,20…+0,83% | 3.17 | >99% | 38 | +336 USD |
| CFD · wzrost | 79 | 18 / 61 | -0.786% | -0,99…-0,58% | -7.51 | <1% | 18 | -621 USD |
| kupno · wzrost | 79 | 6 / 73 | -1.681% | -1,89…-1,48% | -15.99 | <1% | 6 | -1328 USD |
| opcja · spadek | 65 | 36 / 29 | +3.281% | -0,33…+6,89% | 1.78 | 96% | 35 | +2133 USD |
| opcja · wzrost | 79 | 15 / 64 | -10.743% | -12,88…-8,60% | -9.84 | <1% | 15 | -8487 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.702% | -10,93…-2,47% | -3.1 | <1% | 1 | -1005 USD |
| H3 wybicie 20 świec · krypto | 65 | 22 / 43 | -2.207% | -4,03…-0,38% | -2.37 | <1% | 22 | -1435 USD |
| H4 kup i sprzedaj naraz · krypto | 176 | 60 / 116 | -1.738% | -3,16…-0,32% | -2.4 | <1% | 57 | -3059 USD |
| H5 powrót do średniej · krypto | 57 | 15 / 42 | -3.233% | -5,15…-1,31% | -3.3 | <1% | 15 | -1843 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 66 | 23 / 43 | -2.352% | -4,49…-0,22% | -2.16 | 2% | 22 | -1552 USD |
| trend spadkowy | 301 | 92 / 209 | -2.131% | -3,16…-1,10% | -4.05 | <1% | 90 | -6415 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.873% | -7,99…+4,24% | -0.6 | 27% | 5 | -225 USD |
| H1 przecięcie średnich · trend spadkowy | 42 | 12 / 30 | -0.955% | -4,11…+2,20% | -0.59 | 28% | 12 | -401 USD |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.702% | -18,75…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 12 | 1 / 11 | -6.452% | -11,23…-1,67% | -2.65 | <1% | 1 | -774 USD |
| H3 wybicie 20 świec · panika | 10 | 3 / 7 | -2.477% | -6,98…+2,02% | -1.08 | 14% | 3 | -248 USD |
| H3 wybicie 20 świec · trend spadkowy | 55 | 19 / 36 | -2.159% | -4,17…-0,15% | -2.1 | 2% | 19 | -1187 USD |
| H4 kup i sprzedaj naraz · panika | 33 | 13 / 20 | -1.557% | -4,64…+1,53% | -0.99 | 16% | 12 | -514 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 143 | 47 / 96 | -1.780% | -3,38…-0,18% | -2.17 | 2% | 45 | -2545 USD |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.190% | -9,35…+0,97% | -1.59 | 6% | 2 | -335 USD |
| H5 powrót do średniej · trend spadkowy | 49 | 13 / 36 | -3.077% | -5,16…-0,99% | -2.89 | <1% | 13 | -1507 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.751% | -8,47…-3,03% | -4.15 | <1% | 0 | -978 USD |
| koszty | 43 | 0 / 43 | -1.838% | -2,62…-1,05% | -4.58 | <1% | 0 | -790 USD |
| stop | 182 | 0 / 182 | -7.023% | -8,08…-5,97% | -13.07 | <1% | 0 | -12782 USD |
| sygnał | 10 | 0 / 10 | -5.035% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 19 | +0.479 pkt % | 1.36 | nie |
| H1 przecięcie średnich | kupno | 7 | +0.137 pkt % | 0.32 | nie |
| H1 przecięcie średnich | opcja | 19 | +5.662 pkt % | 1.39 | nie |
| H2 RSI odbicie | CFD | 5 | +0.001 pkt % | 0.0 | nie |
| H2 RSI odbicie | kupno | 5 | +0.004 pkt % | 0.01 | nie |
| H2 RSI odbicie | opcja | 5 | -0.937 pkt % | -0.31 | nie |
| H3 wybicie 20 świec | CFD | 26 | +0.288 pkt % | 1.14 | nie |
| H3 wybicie 20 świec | kupno | 11 | -0.028 pkt % | -0.12 | nie |
| H3 wybicie 20 świec | opcja | 26 | +2.929 pkt % | 1.08 | nie |
| H4 kup i sprzedaj naraz | CFD | 67 | +0.231 pkt % | 1.25 | nie |
| H4 kup i sprzedaj naraz | kupno | 38 | -0.049 pkt % | -0.24 | nie |
| H4 kup i sprzedaj naraz | opcja | 67 | +3.197 pkt % | 1.6 | nie |
| H5 powrót do średniej | CFD | 20 | -0.096 pkt % | -0.27 | nie |
| H5 powrót do średniej | kupno | 14 | -0.090 pkt % | -0.22 | nie |
| H5 powrót do średniej | opcja | 20 | -1.389 pkt % | -0.38 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48173.8984 | -3.58% (-36 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48173.8984 | -3.74% (-37 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48173.8984 | +3.02% (+30 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1532.39 | -3.68% (-37 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1532.39 | -3.84% (-38 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1532.39 | +3.12% (+31 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.6 | -4.60% (-46 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.6 | -4.76% (-48 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.6 | +4.05% (+40 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7681 | -6.32% (-63 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7681 | -6.48% (-65 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7681 | +5.76% (+58 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 454.18 | -3.04% (-30 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 454.18 | -3.20% (-32 USD) |
| BNB-USD | CFD | spadek | 467.44 | 454.18 | +2.48% (+25 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0468 | -7.07% (-71 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0468 | -7.22% (-72 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0468 | +6.51% (+65 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.26 | -0.08% (-1 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.26 | +0.02% (+0 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.26 | -0.22% (-2 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.2 | -0.08% (-1 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.2 | +0.02% (+0 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.2 | -0.22% (-2 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 749.2 | -0.11% (-1 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 749.2 | -0.01% (-0 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 749.2 | -0.19% (-2 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 105.62 | +0.19% (+2 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 105.62 | +0.39% (+4 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 105.62 | -0.79% (-8 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 126.44 | +0.54% (+5 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 126.44 | +0.74% (+7 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 126.44 | -1.14% (-11 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 67.62 | -0.37% (-4 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 67.62 | -0.17% (-2 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 67.62 | -0.23% (-2 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 234.6 | -0.99% (-10 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 234.6 | -0.79% (-8 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 234.6 | +0.39% (+4 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 307.7 | -0.95% (-9 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 307.7 | -0.75% (-7 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 307.7 | +0.35% (+3 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.24 | -1.94% (-19 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.24 | -1.74% (-17 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.24 | +1.34% (+13 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32340.0 | -0.71% (-7 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32340.0 | -0.51% (-5 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32340.0 | +0.11% (+1 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.09 | -1.07% (-11 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.09 | -0.87% (-9 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.09 | +0.47% (+5 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 85.55 | -0.49% (-5 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 85.55 | -0.29% (-3 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 85.55 | -0.11% (-1 PLN) |
- Suma długich w USD: -326
- Suma długich w EUR: -9
- Suma długich w PLN: -94

To nie jest porada inwestycyjna.