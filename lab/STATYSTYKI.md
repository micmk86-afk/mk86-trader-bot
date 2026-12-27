# Laboratorium na papierze: stan na 2026-12-27 08:45 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 126, na zysk: 43, na stratę: 83; pozycji, które były na minusie i zamknęły się na plusie: 40.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 13 | 0 / 13 | -7.615% | -11,77…-3,46% | -3.6 | <1% | 0 | -990 USD |
| H3 wybicie 20 świec | 23 | 8 / 15 | -2.495% | -4,56…-0,43% | -2.37 | <1% | 8 | -574 USD |
| H4 kup i sprzedaj naraz | 66 | 27 / 39 | -1.450% | -3,50…+0,60% | -1.38 | 8% | 24 | -957 USD |
| H5 powrót do średniej | 24 | 8 / 16 | -0.756% | -2,54…+1,02% | -0.83 | 20% | 8 | -182 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 52 | 22 / 30 | -0.168% | -0,45…+0,11% | -1.18 | 12% | 20 | -88 USD |
| kupno | 22 | 2 / 20 | -1.159% | -1,57…-0,75% | -5.58 | <1% | 2 | -255 USD |
| opcja | 52 | 19 / 33 | -4.539% | -7,56…-1,52% | -2.94 | <1% | 18 | -2360 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 22 | 11 / 11 | -0.159% | -0,57…+0,25% | -0.76 | 22% | 2 | -35 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 126 | 43 / 83 | -2.145% | -3,44…-0,85% | -3.24 | <1% | 40 | -2703 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 30 | 13 / 17 | -0.096% | -0,48…+0,29% | -0.49 | 31% | 11 | -29 USD |
| CFD · wzrost | 22 | 9 / 13 | -0.266% | -0,67…+0,14% | -1.29 | 10% | 9 | -59 USD |
| kupno · wzrost | 22 | 2 / 20 | -1.159% | -1,57…-0,75% | -5.58 | <1% | 2 | -255 USD |
| opcja · spadek | 30 | 10 / 20 | -4.018% | -8,25…+0,21% | -1.86 | 3% | 9 | -1205 USD |
| opcja · wzrost | 22 | 9 / 13 | -5.250% | -9,56…-0,94% | -2.39 | <1% | 9 | -1155 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 13 | 0 / 13 | -7.615% | -11,77…-3,46% | -3.6 | <1% | 0 | -990 USD |
| H3 wybicie 20 świec · krypto | 23 | 8 / 15 | -2.495% | -4,56…-0,43% | -2.37 | <1% | 8 | -574 USD |
| H4 kup i sprzedaj naraz · krypto | 66 | 27 / 39 | -1.450% | -3,50…+0,60% | -1.38 | 8% | 24 | -957 USD |
| H5 powrót do średniej · krypto | 24 | 8 / 16 | -0.756% | -2,54…+1,02% | -0.83 | 20% | 8 | -182 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 24 | 9 / 15 | -2.719% | -6,06…+0,62% | -1.6 | 5% | 8 | -652 USD |
| trend spadkowy | 102 | 34 / 68 | -2.010% | -3,42…-0,60% | -2.8 | <1% | 32 | -2050 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.812% | -13,94…-1,69% | -2.5 | <1% | 0 | -547 USD |
| H1 przecięcie średnich · trend spadkowy | 6 | 0 / 6 | -7.385% | -13,46…-1,30% | -2.38 | <1% | 0 | -443 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.997% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 21 | 7 / 14 | -2.638% | -4,88…-0,39% | -2.3 | 1% | 7 | -554 USD |
| H4 kup i sprzedaj naraz · panika | 12 | 6 / 6 | -0.940% | -6,11…+4,23% | -0.36 | 36% | 5 | -113 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 54 | 21 / 33 | -1.564% | -3,82…+0,69% | -1.36 | 9% | 19 | -844 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.904% | -0,73…+2,54% | 1.09 | 86% | 2 | +27 USD |
| H5 powrót do średniej · trend spadkowy | 21 | 6 / 15 | -0.994% | -3,00…+1,02% | -0.97 | 17% | 6 | -209 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 12 | 0 / 12 | -5.790% | -9,05…-2,53% | -3.48 | <1% | 0 | -695 USD |
| koszty | 28 | 0 / 28 | -1.989% | -3,04…-0,94% | -3.72 | <1% | 0 | -557 USD |
| stop | 39 | 0 / 39 | -7.142% | -9,41…-4,88% | -6.18 | <1% | 0 | -2785 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 5 | -0.479 pkt % | -1.05 | nie |
| H1 przecięcie średnich | opcja | 5 | -6.654 pkt % | -0.96 | nie |
| H3 wybicie 20 świec | CFD | 11 | +0.267 pkt % | 0.74 | nie |
| H3 wybicie 20 świec | kupno | 1 | +0.264 pkt % | 0 | nie |
| H3 wybicie 20 świec | opcja | 11 | +2.279 pkt % | 0.58 | nie |
| H4 kup i sprzedaj naraz | CFD | 20 | +0.335 pkt % | 1.23 | nie |
| H4 kup i sprzedaj naraz | kupno | 7 | -0.385 pkt % | -1.1 | nie |
| H4 kup i sprzedaj naraz | opcja | 20 | +4.428 pkt % | 1.53 | nie |
| H5 powrót do średniej | CFD | 7 | +0.583 pkt % | 2.04 | tak |
| H5 powrót do średniej | kupno | 7 | +0.583 pkt % | 2.03 | tak |
| H5 powrót do średniej | opcja | 7 | +6.824 pkt % | 2.27 | tak |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49567.0898 | -0.79% (-8 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49567.0898 | -0.92% (-9 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49567.0898 | +0.26% (+3 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1589.47 | -0.09% (-1 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1589.47 | -0.22% (-2 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1589.47 | -0.45% (-4 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.23 | -1.95% (-19 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.23 | -2.08% (-21 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.23 | +1.41% (+14 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8062 | -1.67% (-17 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8062 | -1.80% (-18 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8062 | +1.13% (+11 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 469.76 | +0.30% (+3 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 469.76 | +0.16% (+2 USD) |
| BNB-USD | CFD | spadek | 467.44 | 469.76 | -0.83% (-8 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0488 | -3.09% (-31 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0488 | -3.22% (-32 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0488 | +2.55% (+26 USD) |
- Suma długich w USD: -113

To nie jest porada inwestycyjna.