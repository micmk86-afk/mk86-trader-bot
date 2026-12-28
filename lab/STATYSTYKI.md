# Laboratorium na papierze: stan na 2026-12-28 11:23 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 389, na zysk: 117, na stratę: 272; pozycji, które były na minusie i zamknęły się na plusie: 114.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 56 | 17 / 39 | -1.463% | -4,21…+1,28% | -1.05 | 15% | 17 | -626 USD, -193 PLN |
| H2 RSI odbicie | 17 | 1 / 16 | -7.218% | -11,37…-3,07% | -3.41 | <1% | 1 | -1005 USD, -222 PLN |
| H3 wybicie 20 świec | 67 | 24 / 43 | -1.921% | -3,75…-0,09% | -2.06 | 2% | 24 | -1287 USD |
| H4 kup i sprzedaj naraz | 188 | 60 / 128 | -2.802% | -4,47…-1,14% | -3.3 | <1% | 57 | -3058 USD, -2209 PLN |
| H5 powrót do średniej | 61 | 15 / 46 | -3.873% | -5,92…-1,82% | -3.7 | <1% | 15 | -1843 USD, -520 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 155 | 59 / 96 | -0.245% | -0,45…-0,05% | -2.41 | <1% | 57 | -273 USD, -107 PLN |
| kupno | 79 | 6 / 73 | -1.681% | -1,89…-1,48% | -15.99 | <1% | 6 | -1328 USD |
| opcja | 155 | 52 / 103 | -5.971% | -8,45…-3,50% | -4.73 | <1% | 51 | -6219 USD, -3036 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 79 | 22 / 57 | -0.681% | -0,89…-0,47% | -6.48 | <1% | 6 | -538 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| GPW | 20 | 0 / 20 | -15.718% | -24,24…-7,20% | -3.62 | <1% | 0 | -3144 PLN |
| krypto | 369 | 117 / 252 | -2.119% | -3,05…-1,19% | -4.48 | <1% | 114 | -7820 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 76 | 41 / 35 | +0.317% | +0,02…+0,62% | 2.07 | 98% | 39 | +348 USD, -107 PLN |
| CFD · wzrost | 79 | 18 / 61 | -0.786% | -0,99…-0,58% | -7.51 | <1% | 18 | -621 USD |
| kupno · wzrost | 79 | 6 / 73 | -1.681% | -1,89…-1,48% | -15.99 | <1% | 6 | -1328 USD |
| opcja · spadek | 76 | 37 / 39 | -1.011% | -5,28…+3,26% | -0.46 | 32% | 36 | +2268 USD, -3036 PLN |
| opcja · wzrost | 79 | 15 / 64 | -10.744% | -12,88…-8,60% | -9.84 | <1% | 15 | -8487 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · GPW | 2 | 0 / 2 | -9.674% | – | – | – | 0 | -193 PLN |
| H1 przecięcie średnich · krypto | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie · GPW | 2 | 0 / 2 | -11.079% | – | – | – | 0 | -222 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.703% | -10,94…-2,47% | -3.1 | <1% | 1 | -1005 USD |
| H3 wybicie 20 świec · krypto | 67 | 24 / 43 | -1.921% | -3,75…-0,09% | -2.06 | 2% | 24 | -1287 USD |
| H4 kup i sprzedaj naraz · GPW | 12 | 0 / 12 | -18.406% | -31,62…-5,19% | -2.73 | <1% | 0 | -2209 PLN |
| H4 kup i sprzedaj naraz · krypto | 176 | 60 / 116 | -1.738% | -3,16…-0,32% | -2.39 | <1% | 57 | -3058 USD |
| H5 powrót do średniej · GPW | 4 | 0 / 4 | -12.996% | -26,73…+0,74% | -1.85 | 3% | 0 | -520 PLN |
| H5 powrót do średniej · krypto | 57 | 15 / 42 | -3.233% | -5,15…-1,31% | -3.3 | <1% | 15 | -1843 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 2 | 0 / 2 | -40.130% | – | – | – | 0 | -803 PLN |
| panika | 66 | 23 / 43 | -2.352% | -4,49…-0,22% | -2.16 | 2% | 22 | -1552 USD |
| trend spadkowy | 319 | 94 / 225 | -2.587% | -3,63…-1,54% | -4.84 | <1% | 92 | -6268 USD, -1984 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.838% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.873% | -7,99…+4,24% | -0.6 | 27% | 5 | -225 USD |
| H1 przecięcie średnich · trend spadkowy | 44 | 12 / 32 | -1.351% | -4,45…+1,75% | -0.85 | 20% | 12 | -401 USD, -193 PLN |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.703% | -18,75…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 14 | 1 / 13 | -7.114% | -11,77…-2,46% | -2.99 | <1% | 1 | -774 USD, -222 PLN |
| H3 wybicie 20 świec · panika | 10 | 3 / 7 | -2.477% | -6,98…+2,03% | -1.08 | 14% | 3 | -248 USD |
| H3 wybicie 20 świec · trend spadkowy | 57 | 21 / 36 | -1.824% | -3,84…+0,19% | -1.77 | 4% | 21 | -1040 USD |
| H4 kup i sprzedaj naraz · boczny | 2 | 0 / 2 | -40.130% | – | – | – | 0 | -803 PLN |
| H4 kup i sprzedaj naraz · panika | 33 | 13 / 20 | -1.557% | -4,64…+1,53% | -0.99 | 16% | 12 | -514 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 151 | 47 / 104 | -2.380% | -4,02…-0,74% | -2.85 | <1% | 45 | -2545 USD, -1049 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.838% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.190% | -9,35…+0,97% | -1.59 | 6% | 2 | -335 USD |
| H5 powrót do średniej · trend spadkowy | 53 | 13 / 40 | -3.825% | -6,07…-1,58% | -3.34 | <1% | 13 | -1508 USD, -520 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.751% | -8,47…-3,03% | -4.15 | <1% | 0 | -978 USD |
| koszty | 43 | 0 / 43 | -1.838% | -2,62…-1,05% | -4.58 | <1% | 0 | -790 USD |
| stop | 200 | 0 / 200 | -7.867% | -9,18…-6,55% | -11.73 | <1% | 0 | -12783 USD, -2950 PLN |
| sygnał | 12 | 0 / 12 | -5.808% | -9,73…-1,89% | -2.9 | <1% | 0 | -504 USD, -193 PLN |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 19 | +0.479 pkt % | 1.36 | nie |
| H1 przecięcie średnich | kupno | 7 | +0.137 pkt % | 0.32 | nie |
| H1 przecięcie średnich | opcja | 19 | +5.662 pkt % | 1.39 | nie |
| H2 RSI odbicie | CFD | 6 | +0.001 pkt % | 0.0 | nie |
| H2 RSI odbicie | kupno | 5 | +0.004 pkt % | 0.01 | nie |
| H2 RSI odbicie | opcja | 6 | -0.784 pkt % | -0.32 | nie |
| H3 wybicie 20 świec | CFD | 25 | +0.485 pkt % | 1.97 | nie |
| H3 wybicie 20 świec | kupno | 11 | -0.028 pkt % | -0.12 | nie |
| H3 wybicie 20 świec | opcja | 25 | +5.216 pkt % | 1.98 | nie |
| H4 kup i sprzedaj naraz | CFD | 66 | +0.243 pkt % | 1.29 | nie |
| H4 kup i sprzedaj naraz | kupno | 36 | -0.048 pkt % | -0.22 | nie |
| H4 kup i sprzedaj naraz | opcja | 66 | +3.345 pkt % | 1.65 | nie |
| H5 powrót do średniej | CFD | 21 | -0.091 pkt % | -0.27 | nie |
| H5 powrót do średniej | kupno | 14 | -0.090 pkt % | -0.22 | nie |
| H5 powrót do średniej | opcja | 21 | -1.325 pkt % | -0.38 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48156.3516 | -3.62% (-36 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48156.3516 | -3.78% (-38 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48156.3516 | +3.06% (+31 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1532.9 | -3.65% (-36 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1532.9 | -3.81% (-38 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1532.9 | +3.09% (+31 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.54 | -4.70% (-47 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.54 | -4.86% (-49 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.54 | +4.14% (+41 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.767 | -6.46% (-65 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.767 | -6.62% (-66 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.767 | +5.90% (+59 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 455.28 | -2.80% (-28 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 455.28 | -2.96% (-30 USD) |
| BNB-USD | CFD | spadek | 467.44 | 455.28 | +2.24% (+22 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.047 | -6.65% (-66 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.047 | -6.81% (-68 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.047 | +6.09% (+61 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.14 | -0.15% (-2 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.14 | -0.06% (-1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.14 | -0.15% (-1 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.045 | -0.20% (-2 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.045 | -0.10% (-1 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.045 | -0.10% (-1 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 748.36 | -0.23% (-2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 748.36 | -0.13% (-1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 748.36 | -0.08% (-1 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 106.4 | +0.93% (+9 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 106.4 | +1.13% (+11 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 106.4 | -1.54% (-15 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 127.78 | +1.61% (+16 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 127.78 | +1.81% (+18 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 127.78 | -2.21% (-22 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.36 | +0.72% (+7 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.36 | +0.92% (+9 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.36 | -1.33% (-13 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 236.75 | -0.08% (-1 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 236.75 | +0.12% (+1 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 236.75 | -0.52% (-5 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 308.8 | -0.59% (-6 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 308.8 | -0.40% (-4 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 308.8 | -0.01% (-0 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.95 | -1.00% (-10 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.95 | -0.80% (-8 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.95 | +0.39% (+4 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32560.0 | -0.03% (-0 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32560.0 | +0.17% (+2 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32560.0 | -0.57% (-6 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.5 | +0.03% (+0 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.5 | +0.23% (+2 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.5 | -0.63% (-6 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.36 | +0.45% (+5 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.36 | +0.65% (+6 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.36 | -1.05% (-11 PLN) |
- Suma długich w USD: -322
- Suma długich w EUR: -12
- Suma długich w PLN: -16

To nie jest porada inwestycyjna.