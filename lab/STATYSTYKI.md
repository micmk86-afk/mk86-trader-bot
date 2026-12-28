# Laboratorium na papierze: stan na 2026-12-28 10:27 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 379, na zysk: 115, na stratę: 264; pozycji, które były na minusie i zamknęły się na plusie: 112.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie | 17 | 1 / 16 | -7.220% | -11,37…-3,07% | -3.41 | <1% | 1 | -1005 USD, -222 PLN |
| H3 wybicie 20 świec | 65 | 22 / 43 | -2.208% | -4,03…-0,38% | -2.37 | <1% | 22 | -1435 USD |
| H4 kup i sprzedaj naraz | 184 | 60 / 124 | -2.542% | -4,20…-0,89% | -3.01 | <1% | 57 | -3059 USD, -1619 PLN |
| H5 powrót do średniej | 59 | 15 / 44 | -3.499% | -5,45…-1,55% | -3.52 | <1% | 15 | -1843 USD, -222 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 150 | 58 / 92 | -0.229% | -0,43…-0,03% | -2.2 | 1% | 56 | -286 USD, -58 PLN |
| kupno | 79 | 6 / 73 | -1.681% | -1,89…-1,48% | -15.99 | <1% | 6 | -1328 USD |
| opcja | 150 | 51 / 99 | -5.573% | -8,06…-3,09% | -4.39 | <1% | 50 | -6354 USD, -2006 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 79 | 22 / 57 | -0.681% | -0,89…-0,47% | -6.48 | <1% | 6 | -538 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| GPW | 12 | 0 / 12 | -17.192% | -30,22…-4,16% | -2.59 | <1% | 0 | -2063 PLN |
| krypto | 367 | 115 / 252 | -2.171% | -3,10…-1,24% | -4.59 | <1% | 112 | -7967 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 71 | 40 / 31 | +0.392% | +0,08…+0,70% | 2.5 | >99% | 38 | +336 USD, -58 PLN |
| CFD · wzrost | 79 | 18 / 61 | -0.786% | -0,99…-0,58% | -7.51 | <1% | 18 | -621 USD |
| kupno · wzrost | 79 | 6 / 73 | -1.681% | -1,89…-1,48% | -15.99 | <1% | 6 | -1328 USD |
| opcja · spadek | 71 | 36 / 35 | +0.179% | -4,14…+4,50% | 0.08 | 53% | 35 | +2133 USD, -2006 PLN |
| opcja · wzrost | 79 | 15 / 64 | -10.742% | -12,88…-8,60% | -9.84 | <1% | 15 | -8486 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 54 | 17 / 37 | -1.159% | -3,94…+1,62% | -0.82 | 21% | 17 | -626 USD |
| H2 RSI odbicie · GPW | 2 | 0 / 2 | -11.105% | – | – | – | 0 | -222 PLN |
| H2 RSI odbicie · krypto | 15 | 1 / 14 | -6.703% | -10,93…-2,47% | -3.1 | <1% | 1 | -1005 USD |
| H3 wybicie 20 świec · krypto | 65 | 22 / 43 | -2.208% | -4,03…-0,38% | -2.37 | <1% | 22 | -1435 USD |
| H4 kup i sprzedaj naraz · GPW | 8 | 0 / 8 | -20.235% | -39,11…-1,36% | -2.1 | 2% | 0 | -1619 PLN |
| H4 kup i sprzedaj naraz · krypto | 176 | 60 / 116 | -1.738% | -3,16…-0,32% | -2.4 | <1% | 57 | -3059 USD |
| H5 powrót do średniej · GPW | 2 | 0 / 2 | -11.105% | – | – | – | 0 | -222 PLN |
| H5 powrót do średniej · krypto | 57 | 15 / 42 | -3.232% | -5,15…-1,31% | -3.3 | <1% | 15 | -1843 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 2 | 0 / 2 | -40.130% | – | – | – | 0 | -803 PLN |
| panika | 66 | 23 / 43 | -2.352% | -4,49…-0,22% | -2.16 | 2% | 22 | -1552 USD |
| trend spadkowy | 309 | 92 / 217 | -2.368% | -3,40…-1,33% | -4.49 | <1% | 90 | -6415 USD, -903 PLN |
| trend wzrostowy | 2 | 0 / 2 | -17.861% | – | – | – | 0 | -357 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 12 | 5 / 7 | -1.873% | -7,99…+4,24% | -0.6 | 27% | 5 | -225 USD |
| H1 przecięcie średnich · trend spadkowy | 42 | 12 / 30 | -0.955% | -4,11…+2,20% | -0.59 | 28% | 12 | -401 USD |
| H2 RSI odbicie · panika | 3 | 0 / 3 | -7.702% | -18,75…+3,35% | -1.37 | 9% | 0 | -231 USD |
| H2 RSI odbicie · trend spadkowy | 14 | 1 / 13 | -7.117% | -11,78…-2,46% | -2.99 | <1% | 1 | -774 USD, -222 PLN |
| H3 wybicie 20 świec · panika | 10 | 3 / 7 | -2.477% | -6,98…+2,02% | -1.08 | 14% | 3 | -248 USD |
| H3 wybicie 20 świec · trend spadkowy | 55 | 19 / 36 | -2.159% | -4,17…-0,15% | -2.1 | 2% | 19 | -1187 USD |
| H4 kup i sprzedaj naraz · boczny | 2 | 0 / 2 | -40.130% | – | – | – | 0 | -803 PLN |
| H4 kup i sprzedaj naraz · panika | 33 | 13 / 20 | -1.557% | -4,64…+1,53% | -0.99 | 16% | 12 | -514 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 147 | 47 / 100 | -2.044% | -3,65…-0,44% | -2.49 | <1% | 45 | -2545 USD, -459 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 2 | 0 / 2 | -17.861% | – | – | – | 0 | -357 PLN |
| H5 powrót do średniej · panika | 8 | 2 / 6 | -4.190% | -9,35…+0,97% | -1.59 | 6% | 2 | -335 USD |
| H5 powrót do średniej · trend spadkowy | 51 | 13 / 38 | -3.391% | -5,52…-1,27% | -3.13 | <1% | 13 | -1507 USD, -222 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.751% | -8,47…-3,03% | -4.15 | <1% | 0 | -978 USD |
| koszty | 43 | 0 / 43 | -1.838% | -2,62…-1,05% | -4.58 | <1% | 0 | -790 USD |
| stop | 194 | 0 / 194 | -7.652% | -8,95…-6,35% | -11.53 | <1% | 0 | -12782 USD, -2063 PLN |
| sygnał | 10 | 0 / 10 | -5.035% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 19 | +0.479 pkt % | 1.36 | nie |
| H1 przecięcie średnich | kupno | 7 | +0.137 pkt % | 0.32 | nie |
| H1 przecięcie średnich | opcja | 19 | +5.662 pkt % | 1.39 | nie |
| H2 RSI odbicie | CFD | 6 | +0.001 pkt % | 0.0 | nie |
| H2 RSI odbicie | kupno | 5 | +0.004 pkt % | 0.01 | nie |
| H2 RSI odbicie | opcja | 6 | -0.783 pkt % | -0.32 | nie |
| H3 wybicie 20 świec | CFD | 25 | +0.407 pkt % | 1.76 | nie |
| H3 wybicie 20 świec | kupno | 11 | -0.028 pkt % | -0.12 | nie |
| H3 wybicie 20 świec | opcja | 25 | +4.302 pkt % | 1.76 | nie |
| H4 kup i sprzedaj naraz | CFD | 67 | +0.239 pkt % | 1.29 | nie |
| H4 kup i sprzedaj naraz | kupno | 37 | -0.048 pkt % | -0.23 | nie |
| H4 kup i sprzedaj naraz | opcja | 67 | +3.287 pkt % | 1.65 | nie |
| H5 powrót do średniej | CFD | 21 | -0.091 pkt % | -0.27 | nie |
| H5 powrót do średniej | kupno | 14 | -0.090 pkt % | -0.22 | nie |
| H5 powrót do średniej | opcja | 21 | -1.322 pkt % | -0.38 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48288.9414 | -3.35% (-34 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48288.9414 | -3.51% (-35 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48288.9414 | +2.79% (+28 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1534.97 | -3.52% (-35 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1534.97 | -3.68% (-37 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1534.97 | +2.96% (+30 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.67 | -4.49% (-45 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.67 | -4.65% (-46 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.67 | +3.93% (+39 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7693 | -6.18% (-62 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7693 | -6.34% (-63 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7693 | +5.62% (+56 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 455.19 | -2.82% (-28 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 455.19 | -2.98% (-30 USD) |
| BNB-USD | CFD | spadek | 467.44 | 455.19 | +2.26% (+23 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.047 | -6.69% (-67 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.047 | -6.85% (-68 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.047 | +6.13% (+61 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 171.1 | -0.18% (-2 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 171.1 | -0.08% (-1 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 171.1 | -0.12% (-1 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.04 | -0.20% (-2 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.04 | -0.10% (-1 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.04 | -0.10% (-1 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 748.32 | -0.23% (-2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 748.32 | -0.13% (-1 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 748.32 | -0.07% (-1 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 106.26 | +0.80% (+8 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 106.26 | +1.00% (+10 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 106.26 | -1.40% (-14 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 127.12 | +1.08% (+11 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 127.12 | +1.28% (+13 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 127.12 | -1.69% (-17 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.16 | +0.43% (+4 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.16 | +0.63% (+6 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.16 | -1.03% (-10 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 235.95 | -0.42% (-4 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 235.95 | -0.22% (-2 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 235.95 | -0.18% (-2 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 309.5 | -0.37% (-4 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 309.5 | -0.17% (-2 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 309.5 | -0.23% (-2 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.84 | -1.14% (-11 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.84 | -0.94% (-9 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.84 | +0.54% (+5 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32520.0 | -0.15% (-2 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32520.0 | +0.05% (+0 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32520.0 | -0.45% (-4 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.28 | -0.56% (-6 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.28 | -0.36% (-4 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.28 | -0.04% (-0 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 86.2 | +0.27% (+3 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 86.2 | +0.46% (+5 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 86.2 | -0.87% (-9 PLN) |
- Suma długich w USD: -314
- Suma długich w EUR: -12
- Suma długich w PLN: -37

To nie jest porada inwestycyjna.