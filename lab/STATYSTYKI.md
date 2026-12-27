# Laboratorium na papierze: stan na 2026-12-27 23:34 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 244, na zysk: 67, na stratę: 177; pozycji, które były na minusie i zamknęły się na plusie: 64.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 39 | 5 / 34 | -5.066% | -7,31…-2,82% | -4.43 | <1% | 5 | -1976 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.408% | -3,52…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 50 | 10 / 40 | -4.150% | -5,86…-2,44% | -4.77 | <1% | 10 | -2075 USD |
| H4 kup i sprzedaj naraz | 118 | 38 / 80 | -2.457% | -3,89…-1,02% | -3.36 | <1% | 35 | -2900 USD |
| H5 powrót do średniej | 34 | 13 / 21 | -0.996% | -2,74…+0,75% | -1.12 | 13% | 13 | -339 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 95 | 34 / 61 | -0.365% | -0,56…-0,17% | -3.61 | <1% | 32 | -347 USD |
| kupno | 54 | 6 / 48 | -1.360% | -1,61…-1,11% | -10.5 | <1% | 6 | -734 USD |
| opcja | 95 | 27 / 68 | -6.579% | -8,69…-4,47% | -6.12 | <1% | 26 | -6250 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 54 | 22 / 32 | -0.360% | -0,61…-0,11% | -2.78 | <1% | 6 | -194 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 244 | 67 / 177 | -3.005% | -3,90…-2,10% | -6.55 | <1% | 64 | -7331 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 41 | 16 / 25 | -0.230% | -0,54…+0,08% | -1.44 | 7% | 14 | -94 USD |
| CFD · wzrost | 54 | 18 / 36 | -0.467% | -0,72…-0,21% | -3.62 | <1% | 18 | -252 USD |
| kupno · wzrost | 54 | 6 / 48 | -1.360% | -1,61…-1,11% | -10.5 | <1% | 6 | -734 USD |
| opcja · spadek | 41 | 12 / 29 | -5.348% | -8,77…-1,92% | -3.06 | <1% | 11 | -2193 USD |
| opcja · wzrost | 54 | 15 / 39 | -7.514% | -10,16…-4,87% | -5.56 | <1% | 15 | -4057 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 39 | 5 / 34 | -5.066% | -7,31…-2,82% | -4.43 | <1% | 5 | -1976 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.408% | -3,52…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 50 | 10 / 40 | -4.150% | -5,86…-2,44% | -4.77 | <1% | 10 | -2075 USD |
| H4 kup i sprzedaj naraz · krypto | 118 | 38 / 80 | -2.457% | -3,89…-1,02% | -3.36 | <1% | 35 | -2900 USD |
| H5 powrót do średniej · krypto | 34 | 13 / 21 | -0.996% | -2,74…+0,75% | -1.12 | 13% | 13 | -339 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 46 | 15 / 31 | -3.027% | -5,22…-0,83% | -2.7 | <1% | 14 | -1393 USD |
| trend spadkowy | 198 | 52 / 146 | -2.999% | -3,99…-2,01% | -5.96 | <1% | 50 | -5938 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.503% | -9,96…+0,96% | -1.62 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 29 | 2 / 27 | -5.260% | -7,68…-2,84% | -4.26 | <1% | 2 | -1525 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.408% | -3,52…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.530% | -8,60…-0,46% | -2.18 | 1% | 1 | -362 USD |
| H3 wybicie 20 świec · trend spadkowy | 42 | 9 / 33 | -4.077% | -5,97…-2,18% | -4.22 | <1% | 9 | -1712 USD |
| H4 kup i sprzedaj naraz · panika | 23 | 9 / 14 | -2.080% | -5,42…+1,26% | -1.22 | 11% | 8 | -478 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 95 | 29 / 66 | -2.549% | -4,14…-0,95% | -3.13 | <1% | 27 | -2421 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.031% | -6,95…+2,89% | -0.81 | 21% | 2 | -102 USD |
| H5 powrót do średniej · trend spadkowy | 29 | 11 / 18 | -0.818% | -2,71…+1,07% | -0.85 | 20% | 11 | -237 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.729% | -8,44…-3,02% | -4.15 | <1% | 0 | -974 USD |
| koszty | 43 | 0 / 43 | -1.848% | -2,64…-1,06% | -4.6 | <1% | 0 | -795 USD |
| stop | 107 | 0 / 107 | -6.805% | -8,11…-5,50% | -10.25 | <1% | 0 | -7282 USD |
| sygnał | 10 | 0 / 10 | -6.173% | -10,37…-1,98% | -2.89 | <1% | 0 | -617 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 13 | -0.176 pkt % | -0.7 | nie |
| H1 przecięcie średnich | kupno | 7 | +0.081 pkt % | 0.21 | nie |
| H1 przecięcie średnich | opcja | 13 | -1.625 pkt % | -0.55 | nie |
| H2 RSI odbicie | CFD | 1 | +1.241 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.247 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.651 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 18 | -0.267 pkt % | -0.91 | nie |
| H3 wybicie 20 świec | kupno | 10 | -0.742 pkt % | -2.45 | nie |
| H3 wybicie 20 świec | opcja | 18 | -3.455 pkt % | -1.06 | nie |
| H4 kup i sprzedaj naraz | CFD | 40 | +0.211 pkt % | 0.96 | nie |
| H4 kup i sprzedaj naraz | kupno | 24 | +0.162 pkt % | 0.58 | nie |
| H4 kup i sprzedaj naraz | opcja | 40 | +2.810 pkt % | 1.19 | nie |
| H5 powrót do średniej | CFD | 12 | +1.055 pkt % | 4.11 | tak |
| H5 powrót do średniej | kupno | 8 | +1.167 pkt % | 4.42 | tak |
| H5 powrót do średniej | opcja | 12 | +10.489 pkt % | 4.05 | tak |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H2 RSI odbicie | CFD: **bez znaczenia**
- H2 RSI odbicie | kupno: **bez znaczenia**
- H2 RSI odbicie | opcja: **bez znaczenia**
- H3 wybicie 20 świec | CFD: **zaszkodził**
- H3 wybicie 20 świec | kupno: **zaszkodził**
- H3 wybicie 20 świec | opcja: **zaszkodził**
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **zaszkodził**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49544.3594 | -0.84% (-8 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49544.3594 | -0.99% (-10 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49544.3594 | +0.29% (+3 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1585.96 | -0.32% (-3 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1585.96 | -0.47% (-5 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1585.96 | -0.23% (-2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.09 | -2.17% (-22 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.09 | -2.32% (-23 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.09 | +1.63% (+16 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7966 | -2.85% (-29 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7966 | -3.00% (-30 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7966 | +2.30% (+23 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 466.22 | -0.40% (-4 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 466.22 | -0.55% (-6 USD) |
| BNB-USD | CFD | spadek | 467.17 | 466.22 | -0.14% (-1 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0483 | -4.04% (-40 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0483 | -4.19% (-42 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0483 | +3.49% (+35 USD) |
- Suma długich w USD: -148

To nie jest porada inwestycyjna.