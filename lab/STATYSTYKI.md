# Laboratorium na papierze: stan na 2026-12-27 15:53 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 188, na zysk: 59, na stratę: 129; pozycji, które były na minusie i zamknęły się na plusie: 56.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 25 | 0 / 25 | -6.136% | -8,77…-3,51% | -4.57 | <1% | 0 | -1534 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 38 | 10 / 28 | -3.285% | -5,04…-1,53% | -3.67 | <1% | 10 | -1248 USD |
| H4 kup i sprzedaj naraz | 92 | 39 / 53 | -1.212% | -2,81…+0,39% | -1.49 | 7% | 36 | -1115 USD |
| H5 powrót do średniej | 30 | 9 / 21 | -1.595% | -3,40…+0,21% | -1.73 | 4% | 9 | -478 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 74 | 30 / 44 | -0.220% | -0,44…+0,00% | -1.96 | 2% | 28 | -163 USD |
| kupno | 40 | 5 / 35 | -1.165% | -1,45…-0,88% | -8.02 | <1% | 5 | -466 USD |
| opcja | 74 | 24 / 50 | -5.121% | -7,50…-2,74% | -4.21 | <1% | 23 | -3789 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 40 | 20 / 20 | -0.165% | -0,45…+0,12% | -1.13 | 13% | 5 | -66 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 188 | 59 / 129 | -2.350% | -3,35…-1,35% | -4.63 | <1% | 56 | -4418 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 34 | 14 / 20 | -0.159% | -0,51…+0,19% | -0.9 | 18% | 12 | -54 USD |
| CFD · wzrost | 40 | 16 / 24 | -0.272% | -0,56…+0,01% | -1.88 | 3% | 16 | -109 USD |
| kupno · wzrost | 40 | 5 / 35 | -1.165% | -1,45…-0,88% | -8.02 | <1% | 5 | -466 USD |
| opcja · spadek | 34 | 10 / 24 | -4.659% | -8,47…-0,85% | -2.4 | <1% | 9 | -1584 USD |
| opcja · wzrost | 40 | 14 / 26 | -5.513% | -8,55…-2,48% | -3.56 | <1% | 14 | -2205 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 25 | 0 / 25 | -6.136% | -8,77…-3,51% | -4.57 | <1% | 0 | -1534 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 38 | 10 / 28 | -3.285% | -5,04…-1,53% | -3.67 | <1% | 10 | -1248 USD |
| H4 kup i sprzedaj naraz · krypto | 92 | 39 / 53 | -1.212% | -2,81…+0,39% | -1.49 | 7% | 36 | -1115 USD |
| H5 powrót do średniej · krypto | 30 | 9 / 21 | -1.595% | -3,40…+0,21% | -1.73 | 4% | 9 | -478 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 35 | 12 / 23 | -2.818% | -5,41…-0,23% | -2.13 | 2% | 11 | -986 USD |
| trend spadkowy | 153 | 47 / 106 | -2.243% | -3,31…-1,17% | -4.1 | <1% | 45 | -3432 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.812% | -13,94…-1,69% | -2.5 | <1% | 0 | -547 USD |
| H1 przecięcie średnich · trend spadkowy | 18 | 0 / 18 | -5.485% | -8,33…-2,64% | -3.78 | <1% | 0 | -987 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 5 | 1 / 4 | -3.598% | -8,29…+1,09% | -1.5 | 7% | 1 | -180 USD |
| H3 wybicie 20 świec · trend spadkowy | 33 | 9 / 24 | -3.238% | -5,16…-1,32% | -3.31 | <1% | 9 | -1068 USD |
| H4 kup i sprzedaj naraz · panika | 18 | 9 / 9 | -0.887% | -4,74…+2,96% | -0.45 | 33% | 8 | -160 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 74 | 30 / 44 | -1.291% | -3,06…+0,47% | -1.43 | 8% | 28 | -955 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.002% | -6,90…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 25 | 7 / 18 | -1.513% | -3,49…+0,46% | -1.5 | 7% | 7 | -378 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.728% | -8,68…-2,78% | -3.81 | <1% | 0 | -802 USD |
| koszty | 41 | 0 / 41 | -1.926% | -2,74…-1,11% | -4.63 | <1% | 0 | -790 USD |
| stop | 67 | 0 / 67 | -6.632% | -8,25…-5,02% | -8.04 | <1% | 0 | -4444 USD |
| sygnał | 7 | 0 / 7 | -6.210% | -11,45…-0,97% | -2.32 | 1% | 0 | -435 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 8 | -0.130 pkt % | -0.59 | nie |
| H1 przecięcie średnich | kupno | 3 | +0.208 pkt % | 1.09 | nie |
| H1 przecięcie średnich | opcja | 8 | -1.811 pkt % | -0.5 | nie |
| H2 RSI odbicie | CFD | 1 | +1.244 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.251 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.716 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 16 | +0.060 pkt % | 0.21 | nie |
| H3 wybicie 20 świec | kupno | 6 | -0.287 pkt % | -0.82 | nie |
| H3 wybicie 20 świec | opcja | 16 | +0.195 pkt % | 0.06 | nie |
| H4 kup i sprzedaj naraz | CFD | 31 | +0.352 pkt % | 1.45 | nie |
| H4 kup i sprzedaj naraz | kupno | 18 | +0.301 pkt % | 0.93 | nie |
| H4 kup i sprzedaj naraz | opcja | 31 | +4.337 pkt % | 1.67 | nie |
| H5 powrót do średniej | CFD | 10 | +0.343 pkt % | 1.1 | nie |
| H5 powrót do średniej | kupno | 8 | +0.393 pkt % | 1.26 | nie |
| H5 powrót do średniej | opcja | 10 | +4.251 pkt % | 1.34 | nie |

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
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 49814.6602 | -0.29% (-3 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49814.6602 | -0.43% (-4 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49814.6602 | -0.25% (-2 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1593.1899 | +0.15% (+1 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1593.1899 | +0.01% (+0 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1593.1899 | -0.69% (-7 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.4 | -1.67% (-17 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.4 | -1.81% (-18 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.4 | +1.13% (+11 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8029 | -2.07% (-21 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8029 | -2.21% (-22 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8029 | +1.53% (+15 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 469.03 | +0.14% (+1 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 469.03 | +0.00% (+0 USD) |
| BNB-USD | CFD | spadek | 467.44 | 469.03 | -0.68% (-7 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0485 | -3.66% (-37 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0485 | -3.80% (-38 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0485 | +3.12% (+31 USD) |
- Suma długich w USD: -115

To nie jest porada inwestycyjna.