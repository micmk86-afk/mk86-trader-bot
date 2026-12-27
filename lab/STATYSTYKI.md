# Laboratorium na papierze: stan na 2026-12-27 13:59 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 151, na zysk: 57, na stratę: 94; pozycji, które były na minusie i zamknęły się na plusie: 54.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 16 | 0 / 16 | -6.813% | -10,34…-3,29% | -3.79 | <1% | 0 | -1090 USD |
| H3 wybicie 20 świec | 23 | 10 / 13 | -1.784% | -3,71…+0,14% | -1.82 | 3% | 10 | -410 USD |
| H4 kup i sprzedaj naraz | 86 | 39 / 47 | -0.913% | -2,58…+0,75% | -1.08 | 14% | 36 | -785 USD |
| H5 powrót do średniej | 26 | 8 / 18 | -1.193% | -3,01…+0,62% | -1.29 | 10% | 8 | -310 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 61 | 28 / 33 | -0.094% | -0,34…+0,16% | -0.73 | 23% | 26 | -57 USD |
| kupno | 29 | 5 / 24 | -0.935% | -1,28…-0,59% | -5.32 | <1% | 5 | -271 USD |
| opcja | 61 | 24 / 37 | -3.717% | -6,44…-1,00% | -2.68 | <1% | 23 | -2268 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 29 | 18 / 11 | +0.065% | -0,28…+0,41% | 0.37 | 64% | 5 | +19 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 151 | 57 / 94 | -1.719% | -2,85…-0,59% | -2.98 | <1% | 54 | -2596 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 32 | 13 / 19 | -0.139% | -0,51…+0,23% | -0.75 | 23% | 11 | -45 USD |
| CFD · wzrost | 29 | 15 / 14 | -0.043% | -0,39…+0,30% | -0.25 | 40% | 15 | -13 USD |
| kupno · wzrost | 29 | 5 / 24 | -0.935% | -1,28…-0,59% | -5.32 | <1% | 5 | -271 USD |
| opcja · spadek | 32 | 10 / 22 | -4.453% | -8,46…-0,45% | -2.18 | 1% | 9 | -1425 USD |
| opcja · wzrost | 29 | 14 / 15 | -2.906% | -6,60…+0,79% | -1.54 | 6% | 14 | -843 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 16 | 0 / 16 | -6.813% | -10,34…-3,29% | -3.79 | <1% | 0 | -1090 USD |
| H3 wybicie 20 świec · krypto | 23 | 10 / 13 | -1.784% | -3,71…+0,14% | -1.82 | 3% | 10 | -410 USD |
| H4 kup i sprzedaj naraz · krypto | 86 | 39 / 47 | -0.913% | -2,58…+0,75% | -1.08 | 14% | 36 | -785 USD |
| H5 powrót do średniej · krypto | 26 | 8 / 18 | -1.193% | -3,01…+0,62% | -1.29 | 10% | 8 | -310 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 29 | 12 / 17 | -2.296% | -5,25…+0,66% | -1.52 | 6% | 11 | -666 USD |
| trend spadkowy | 122 | 45 / 77 | -1.582% | -2,80…-0,36% | -2.55 | <1% | 43 | -1930 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.790% | -13,89…-1,69% | -2.5 | <1% | 0 | -545 USD |
| H1 przecięcie średnich · trend spadkowy | 9 | 0 / 9 | -6.053% | -10,42…-1,68% | -2.72 | <1% | 0 | -545 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 21 | 9 / 12 | -1.861% | -3,96…+0,24% | -1.73 | 4% | 9 | -391 USD |
| H4 kup i sprzedaj naraz · panika | 15 | 9 / 6 | +0.003% | -4,31…+4,32% | 0.0 | 50% | 8 | +0 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 71 | 30 / 41 | -1.106% | -2,91…+0,70% | -1.2 | 12% | 28 | -785 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.029% | -6,94…+2,88% | -0.81 | 21% | 2 | -101 USD |
| H5 powrót do średniej · trend spadkowy | 21 | 6 / 15 | -0.994% | -2,97…+0,98% | -0.99 | 16% | 6 | -209 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.703% | -8,63…-2,77% | -3.82 | <1% | 0 | -798 USD |
| koszty | 35 | 0 / 35 | -1.831% | -2,71…-0,95% | -4.1 | <1% | 0 | -641 USD |
| stop | 38 | 0 / 38 | -7.268% | -9,57…-4,96% | -6.18 | <1% | 0 | -2762 USD |
| sygnał | 7 | 0 / 7 | -6.265% | -11,55…-0,98% | -2.33 | <1% | 0 | -439 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 5 | +0.091 pkt % | 0.69 | nie |
| H1 przecięcie średnich | kupno | 1 | +0.576 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 5 | +1.641 pkt % | 0.94 | nie |
| H3 wybicie 20 świec | CFD | 10 | +0.266 pkt % | 0.67 | nie |
| H3 wybicie 20 świec | opcja | 10 | +2.224 pkt % | 0.51 | nie |
| H4 kup i sprzedaj naraz | CFD | 25 | +0.384 pkt % | 1.53 | nie |
| H4 kup i sprzedaj naraz | kupno | 12 | +0.343 pkt % | 1.0 | nie |
| H4 kup i sprzedaj naraz | opcja | 25 | +4.607 pkt % | 1.7 | nie |
| H5 powrót do średniej | CFD | 9 | +0.432 pkt % | 1.47 | nie |
| H5 powrót do średniej | kupno | 8 | +0.626 pkt % | 2.5 | tak |
| H5 powrót do średniej | opcja | 9 | +5.234 pkt % | 1.85 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **bez znaczenia**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | kupno: **bez znaczenia**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49766.8594 | -0.40% (-4 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49766.8594 | -0.53% (-5 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49766.8594 | -0.14% (-1 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1591.61 | +0.04% (+0 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1591.61 | -0.10% (-1 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1591.61 | -0.58% (-6 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.44 | -1.60% (-16 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.44 | -1.74% (-17 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.44 | +1.07% (+11 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.805 | -1.83% (-18 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.805 | -1.96% (-20 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.805 | +1.29% (+13 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 468.94 | +0.18% (+2 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 468.94 | +0.04% (+0 USD) |
| BNB-USD | CFD | spadek | 467.17 | 468.94 | -0.72% (-7 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0487 | -3.20% (-32 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0487 | -3.34% (-33 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0487 | +2.67% (+27 USD) |
- Suma długich w USD: -109

To nie jest porada inwestycyjna.