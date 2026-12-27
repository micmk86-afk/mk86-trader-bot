# Laboratorium na papierze: stan na 2026-12-27 12:20 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 140, na zysk: 51, na stratę: 89; pozycji, które były na minusie i zamknęły się na plusie: 48.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 16 | 0 / 16 | -6.798% | -10,32…-3,27% | -3.78 | <1% | 0 | -1088 USD |
| H3 wybicie 20 świec | 26 | 10 / 16 | -2.143% | -4,01…-0,28% | -2.26 | 1% | 10 | -557 USD |
| H4 kup i sprzedaj naraz | 72 | 33 / 39 | -0.957% | -2,91…+1,00% | -0.96 | 17% | 30 | -689 USD |
| H5 powrót do średniej | 26 | 8 / 18 | -1.187% | -3,02…+0,65% | -1.27 | 10% | 8 | -309 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 57 | 25 / 32 | -0.132% | -0,40…+0,13% | -0.97 | 17% | 23 | -75 USD |
| kupno | 26 | 4 / 22 | -1.032% | -1,41…-0,65% | -5.31 | <1% | 4 | -268 USD |
| opcja | 57 | 22 / 35 | -4.034% | -6,92…-1,14% | -2.74 | <1% | 21 | -2299 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 26 | 14 / 12 | -0.032% | -0,41…+0,35% | -0.16 | 44% | 4 | -8 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 140 | 51 / 89 | -1.888% | -3,10…-0,67% | -3.04 | <1% | 48 | -2643 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 31 | 13 / 18 | -0.125% | -0,50…+0,25% | -0.65 | 26% | 11 | -39 USD |
| CFD · wzrost | 26 | 12 / 14 | -0.139% | -0,52…+0,24% | -0.72 | 24% | 12 | -36 USD |
| kupno · wzrost | 26 | 4 / 22 | -1.032% | -1,41…-0,65% | -5.31 | <1% | 4 | -268 USD |
| opcja · spadek | 31 | 10 / 21 | -4.267% | -8,39…-0,15% | -2.03 | 2% | 9 | -1323 USD |
| opcja · wzrost | 26 | 12 / 14 | -3.756% | -7,84…+0,33% | -1.8 | 4% | 12 | -976 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 16 | 0 / 16 | -6.798% | -10,32…-3,27% | -3.78 | <1% | 0 | -1088 USD |
| H3 wybicie 20 świec · krypto | 26 | 10 / 16 | -2.143% | -4,01…-0,28% | -2.26 | 1% | 10 | -557 USD |
| H4 kup i sprzedaj naraz · krypto | 72 | 33 / 39 | -0.957% | -2,91…+1,00% | -0.96 | 17% | 30 | -689 USD |
| H5 powrót do średniej · krypto | 26 | 8 / 18 | -1.187% | -3,02…+0,65% | -1.27 | 10% | 8 | -309 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 29 | 12 / 17 | -2.299% | -5,26…+0,67% | -1.52 | 6% | 11 | -667 USD |
| trend spadkowy | 111 | 39 / 72 | -1.780% | -3,11…-0,45% | -2.63 | <1% | 37 | -1976 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.812% | -13,94…-1,69% | -2.5 | <1% | 0 | -547 USD |
| H1 przecięcie średnich · trend spadkowy | 9 | 0 / 9 | -6.010% | -10,35…-1,67% | -2.71 | <1% | 0 | -541 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.997% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 24 | 9 / 15 | -2.239% | -4,25…-0,23% | -2.18 | 1% | 9 | -537 USD |
| H4 kup i sprzedaj naraz · panika | 15 | 9 / 6 | +0.002% | -4,33…+4,33% | 0.0 | 50% | 8 | +0 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 57 | 24 / 33 | -1.209% | -3,41…+0,99% | -1.08 | 14% | 22 | -689 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.003% | -6,90…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 21 | 6 / 15 | -0.993% | -3,00…+1,02% | -0.97 | 17% | 6 | -209 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 12 | 0 / 12 | -5.791% | -9,05…-2,53% | -3.48 | <1% | 0 | -695 USD |
| koszty | 29 | 0 / 29 | -1.939% | -2,96…-0,92% | -3.74 | <1% | 0 | -562 USD |
| stop | 41 | 0 / 41 | -7.104% | -9,29…-4,92% | -6.37 | <1% | 0 | -2913 USD |
| sygnał | 7 | 0 / 7 | -6.209% | -11,45…-0,97% | -2.32 | 1% | 0 | -435 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 5 | +0.096 pkt % | 0.73 | nie |
| H1 przecięcie średnich | kupno | 1 | +0.585 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 5 | +1.706 pkt % | 0.97 | nie |
| H3 wybicie 20 świec | CFD | 10 | +0.268 pkt % | 0.67 | nie |
| H3 wybicie 20 świec | opcja | 10 | +2.250 pkt % | 0.51 | nie |
| H4 kup i sprzedaj naraz | CFD | 22 | +0.382 pkt % | 1.53 | nie |
| H4 kup i sprzedaj naraz | kupno | 10 | +0.093 pkt % | 0.26 | nie |
| H4 kup i sprzedaj naraz | opcja | 22 | +4.671 pkt % | 1.72 | nie |
| H5 powrót do średniej | CFD | 9 | +0.226 pkt % | 0.7 | nie |
| H5 powrót do średniej | kupno | 8 | +0.393 pkt % | 1.26 | nie |
| H5 powrót do średniej | opcja | 9 | +3.172 pkt % | 0.95 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **bez znaczenia**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | kupno: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 49979.8984 | +0.04% (+0 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49979.8984 | -0.10% (-1 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49979.8984 | -0.58% (-6 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1597.23 | +0.40% (+4 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1597.23 | +0.27% (+3 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1597.23 | -0.94% (-9 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.54 | -1.44% (-14 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.54 | -1.58% (-16 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.54 | +0.90% (+9 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8083 | -1.41% (-14 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8083 | -1.55% (-15 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8083 | +0.87% (+9 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 470.68 | +0.49% (+5 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 470.68 | +0.36% (+4 USD) |
| BNB-USD | CFD | spadek | 467.44 | 470.68 | -1.03% (-10 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0489 | -2.83% (-28 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0489 | -2.96% (-30 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0489 | +2.29% (+23 USD) |
- Suma długich w USD: -88

To nie jest porada inwestycyjna.