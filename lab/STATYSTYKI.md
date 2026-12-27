# Laboratorium na papierze: stan na 2026-12-27 13:16 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 154, na zysk: 56, na stratę: 98; pozycji, które były na minusie i zamknęły się na plusie: 53.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 16 | 0 / 16 | -6.798% | -10,32…-3,27% | -3.78 | <1% | 0 | -1088 USD |
| H3 wybicie 20 świec | 26 | 10 / 16 | -2.143% | -4,01…-0,28% | -2.25 | 1% | 10 | -557 USD |
| H4 kup i sprzedaj naraz | 86 | 38 / 48 | -0.909% | -2,57…+0,75% | -1.07 | 14% | 35 | -782 USD |
| H5 powrót do średniej | 26 | 8 / 18 | -1.187% | -3,02…+0,65% | -1.27 | 10% | 8 | -309 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 62 | 28 / 34 | -0.106% | -0,35…+0,14% | -0.84 | 20% | 26 | -66 USD |
| kupno | 30 | 5 / 25 | -0.963% | -1,30…-0,62% | -5.57 | <1% | 5 | -289 USD |
| opcja | 62 | 23 / 39 | -3.839% | -6,53…-1,15% | -2.8 | <1% | 22 | -2380 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 30 | 18 / 12 | +0.037% | -0,30…+0,38% | 0.22 | 59% | 5 | +11 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 154 | 56 / 98 | -1.776% | -2,90…-0,66% | -3.11 | <1% | 53 | -2735 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 32 | 13 / 19 | -0.140% | -0,51…+0,23% | -0.75 | 23% | 11 | -45 USD |
| CFD · wzrost | 30 | 15 / 15 | -0.071% | -0,41…+0,27% | -0.41 | 34% | 15 | -21 USD |
| kupno · wzrost | 30 | 5 / 25 | -0.963% | -1,30…-0,62% | -5.57 | <1% | 5 | -289 USD |
| opcja · spadek | 32 | 10 / 22 | -4.450% | -8,46…-0,44% | -2.18 | 1% | 9 | -1424 USD |
| opcja · wzrost | 30 | 13 / 17 | -3.188% | -6,80…+0,43% | -1.73 | 4% | 13 | -956 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 16 | 0 / 16 | -6.798% | -10,32…-3,27% | -3.78 | <1% | 0 | -1088 USD |
| H3 wybicie 20 świec · krypto | 26 | 10 / 16 | -2.143% | -4,01…-0,28% | -2.25 | 1% | 10 | -557 USD |
| H4 kup i sprzedaj naraz · krypto | 86 | 38 / 48 | -0.909% | -2,57…+0,75% | -1.07 | 14% | 35 | -782 USD |
| H5 powrót do średniej · krypto | 26 | 8 / 18 | -1.187% | -3,02…+0,65% | -1.27 | 10% | 8 | -309 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 29 | 12 / 17 | -2.299% | -5,26…+0,67% | -1.52 | 6% | 11 | -667 USD |
| trend spadkowy | 125 | 44 / 81 | -1.655% | -2,85…-0,46% | -2.7 | <1% | 42 | -2069 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.812% | -13,94…-1,69% | -2.5 | <1% | 0 | -547 USD |
| H1 przecięcie średnich · trend spadkowy | 9 | 0 / 9 | -6.010% | -10,35…-1,67% | -2.71 | <1% | 0 | -541 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.997% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 24 | 9 / 15 | -2.239% | -4,25…-0,23% | -2.18 | 1% | 9 | -537 USD |
| H4 kup i sprzedaj naraz · panika | 15 | 9 / 6 | +0.002% | -4,33…+4,33% | 0.0 | 50% | 8 | +0 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 71 | 29 / 42 | -1.101% | -2,91…+0,70% | -1.2 | 12% | 27 | -782 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.002% | -6,90…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 21 | 6 / 15 | -0.993% | -3,00…+1,02% | -0.97 | 17% | 6 | -209 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.728% | -8,68…-2,78% | -3.81 | <1% | 0 | -802 USD |
| koszty | 36 | 0 / 36 | -1.768% | -2,62…-0,91% | -4.05 | <1% | 0 | -637 USD |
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
| H4 kup i sprzedaj naraz | CFD | 25 | +0.385 pkt % | 1.53 | nie |
| H4 kup i sprzedaj naraz | kupno | 12 | +0.345 pkt % | 1.0 | nie |
| H4 kup i sprzedaj naraz | opcja | 25 | +4.621 pkt % | 1.7 | nie |
| H5 powrót do średniej | CFD | 9 | +0.226 pkt % | 0.7 | nie |
| H5 powrót do średniej | kupno | 8 | +0.393 pkt % | 1.26 | nie |
| H5 powrót do średniej | opcja | 9 | +3.171 pkt % | 0.95 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49766.8594 | -0.39% (-4 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49766.8594 | -0.52% (-5 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49766.8594 | -0.15% (-2 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1591.61 | +0.05% (+0 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1591.61 | -0.09% (-1 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1591.61 | -0.59% (-6 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.44 | -1.60% (-16 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.44 | -1.74% (-17 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.44 | +1.07% (+11 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.805 | -1.81% (-18 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.805 | -1.95% (-20 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.805 | +1.28% (+13 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 468.94 | +0.12% (+1 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 468.94 | -0.02% (-0 USD) |
| BNB-USD | CFD | spadek | 467.44 | 468.94 | -0.66% (-7 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0487 | -3.20% (-32 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0487 | -3.34% (-33 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0487 | +2.67% (+27 USD) |
- Suma długich w USD: -109

To nie jest porada inwestycyjna.