# Laboratorium na papierze: stan na 2026-12-27 14:36 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 185, na zysk: 60, na stratę: 125; pozycji, które były na minusie i zamknęły się na plusie: 57.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 25 | 0 / 25 | -6.137% | -8,77…-3,51% | -4.57 | <1% | 0 | -1534 USD |
| H3 wybicie 20 świec | 38 | 10 / 28 | -3.286% | -5,04…-1,53% | -3.67 | <1% | 10 | -1249 USD |
| H4 kup i sprzedaj naraz | 92 | 39 / 53 | -1.212% | -2,81…+0,39% | -1.49 | 7% | 36 | -1115 USD |
| H5 powrót do średniej | 30 | 11 / 19 | -0.541% | -2,46…+1,38% | -0.55 | 29% | 11 | -162 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 73 | 30 / 43 | -0.192% | -0,42…+0,03% | -1.67 | 5% | 28 | -140 USD |
| kupno | 39 | 5 / 34 | -1.174% | -1,47…-0,88% | -7.89 | <1% | 5 | -458 USD |
| opcja | 73 | 25 / 48 | -4.742% | -7,21…-2,28% | -3.77 | <1% | 24 | -3462 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 39 | 19 / 20 | -0.174% | -0,47…+0,12% | -1.17 | 12% | 5 | -68 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 185 | 60 / 125 | -2.195% | -3,21…-1,18% | -4.22 | <1% | 57 | -4060 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 34 | 15 / 19 | -0.090% | -0,44…+0,26% | -0.5 | 31% | 13 | -31 USD |
| CFD · wzrost | 39 | 15 / 24 | -0.281% | -0,57…+0,01% | -1.9 | 3% | 15 | -110 USD |
| kupno · wzrost | 39 | 5 / 34 | -1.174% | -1,47…-0,88% | -7.89 | <1% | 5 | -458 USD |
| opcja · spadek | 34 | 11 / 23 | -3.799% | -7,73…+0,14% | -1.89 | 3% | 10 | -1292 USD |
| opcja · wzrost | 39 | 14 / 25 | -5.564% | -8,68…-2,45% | -3.51 | <1% | 14 | -2170 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 25 | 0 / 25 | -6.137% | -8,77…-3,51% | -4.57 | <1% | 0 | -1534 USD |
| H3 wybicie 20 świec · krypto | 38 | 10 / 28 | -3.286% | -5,04…-1,53% | -3.67 | <1% | 10 | -1249 USD |
| H4 kup i sprzedaj naraz · krypto | 92 | 39 / 53 | -1.212% | -2,81…+0,39% | -1.49 | 7% | 36 | -1115 USD |
| H5 powrót do średniej · krypto | 30 | 11 / 19 | -0.541% | -2,46…+1,38% | -0.55 | 29% | 11 | -162 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 35 | 12 / 23 | -2.818% | -5,41…-0,23% | -2.13 | 2% | 11 | -986 USD |
| trend spadkowy | 150 | 48 / 102 | -2.049% | -3,16…-0,94% | -3.63 | <1% | 46 | -3074 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.812% | -13,94…-1,69% | -2.5 | <1% | 0 | -547 USD |
| H1 przecięcie średnich · trend spadkowy | 18 | 0 / 18 | -5.485% | -8,33…-2,64% | -3.78 | <1% | 0 | -987 USD |
| H3 wybicie 20 świec · panika | 5 | 1 / 4 | -3.599% | -8,29…+1,09% | -1.5 | 7% | 1 | -180 USD |
| H3 wybicie 20 świec · trend spadkowy | 33 | 9 / 24 | -3.238% | -5,16…-1,32% | -3.31 | <1% | 9 | -1069 USD |
| H4 kup i sprzedaj naraz · panika | 18 | 9 / 9 | -0.887% | -4,74…+2,96% | -0.45 | 33% | 8 | -160 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 74 | 30 / 44 | -1.291% | -3,06…+0,47% | -1.43 | 8% | 28 | -955 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.002% | -6,90…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 25 | 9 / 16 | -0.249% | -2,36…+1,86% | -0.23 | 41% | 9 | -62 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.729% | -8,68…-2,78% | -3.81 | <1% | 0 | -802 USD |
| koszty | 39 | 0 / 39 | -1.915% | -2,77…-1,06% | -4.4 | <1% | 0 | -747 USD |
| stop | 65 | 0 / 65 | -6.604% | -8,25…-4,96% | -7.88 | <1% | 0 | -4293 USD |
| sygnał | 7 | 0 / 7 | -6.210% | -11,45…-0,97% | -2.32 | 1% | 0 | -435 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 9 | -0.017 pkt % | -0.08 | nie |
| H1 przecięcie średnich | kupno | 4 | +0.383 pkt % | 1.73 | nie |
| H1 przecięcie średnich | opcja | 9 | -1.227 pkt % | -0.38 | nie |
| H3 wybicie 20 świec | CFD | 16 | +0.060 pkt % | 0.21 | nie |
| H3 wybicie 20 świec | kupno | 6 | -0.287 pkt % | -0.82 | nie |
| H3 wybicie 20 świec | opcja | 16 | +0.193 pkt % | 0.06 | nie |
| H4 kup i sprzedaj naraz | CFD | 33 | +0.320 pkt % | 1.41 | nie |
| H4 kup i sprzedaj naraz | kupno | 20 | +0.255 pkt % | 0.87 | nie |
| H4 kup i sprzedaj naraz | opcja | 33 | +4.022 pkt % | 1.65 | nie |
| H5 powrót do średniej | CFD | 11 | +0.470 pkt % | 1.52 | nie |
| H5 powrót do średniej | kupno | 8 | +0.393 pkt % | 1.26 | nie |
| H5 powrót do średniej | opcja | 11 | +6.042 pkt % | 1.78 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **zaszkodził**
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
| BTC-USD | kupno | wzrost | 49860.25 | 49568.8281 | -0.78% (-8 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49568.8281 | -0.92% (-9 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49568.8281 | +0.25% (+2 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1584.78 | -0.38% (-4 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1584.78 | -0.52% (-5 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1584.78 | -0.16% (-2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.11 | -2.14% (-21 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.11 | -2.28% (-23 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.11 | +1.60% (+16 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7994 | -2.50% (-25 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7994 | -2.64% (-26 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7994 | +1.96% (+20 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 467.59 | -0.17% (-2 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 467.59 | -0.31% (-3 USD) |
| BNB-USD | CFD | spadek | 467.44 | 467.59 | -0.37% (-4 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0483 | -3.98% (-40 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0483 | -4.12% (-41 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0483 | +3.44% (+34 USD) |
- Suma długich w USD: -140

To nie jest porada inwestycyjna.