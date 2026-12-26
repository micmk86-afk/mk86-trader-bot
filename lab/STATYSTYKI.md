# Laboratorium na papierze: stan na 2026-12-26 23:50 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 97, na zysk: 34, na stratę: 63; pozycji, które były na minusie i zamknęły się na plusie: 34.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 9 | 0 / 9 | -8.087% | -13,48…-2,69% | -2.94 | <1% | 0 | -728 USD |
| H3 wybicie 20 świec | 17 | 6 / 11 | -1.934% | -3,90…+0,03% | -1.93 | 3% | 6 | -329 USD |
| H4 kup i sprzedaj naraz | 56 | 24 / 32 | -1.110% | -3,46…+1,24% | -0.93 | 18% | 24 | -622 USD |
| H5 powrót do średniej | 15 | 4 / 11 | -0.882% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 39 | 17 / 22 | -0.121% | -0,47…+0,23% | -0.68 | 25% | 17 | -47 USD |
| kupno | 19 | 2 / 17 | -1.202% | -1,65…-0,76% | -5.32 | <1% | 2 | -228 USD |
| opcja | 39 | 15 / 24 | -3.935% | -7,69…-0,18% | -2.05 | 2% | 15 | -1535 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 19 | 9 / 10 | -0.202% | -0,65…+0,24% | -0.9 | 18% | 2 | -38 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 97 | 34 / 63 | -1.867% | -3,41…-0,32% | -2.36 | <1% | 34 | -1811 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 20 | 10 / 10 | +0.058% | -0,47…+0,59% | 0.21 | 58% | 10 | +12 USD |
| CFD · wzrost | 19 | 7 / 12 | -0.310% | -0,75…+0,13% | -1.38 | 8% | 7 | -59 USD |
| kupno · wzrost | 19 | 2 / 17 | -1.202% | -1,65…-0,76% | -5.32 | <1% | 2 | -228 USD |
| opcja · spadek | 20 | 8 / 12 | -2.015% | -7,90…+3,87% | -0.67 | 25% | 8 | -403 USD |
| opcja · wzrost | 19 | 7 / 12 | -5.956% | -10,54…-1,37% | -2.55 | <1% | 7 | -1132 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 9 | 0 / 9 | -8.087% | -13,48…-2,69% | -2.94 | <1% | 0 | -728 USD |
| H3 wybicie 20 świec · krypto | 17 | 6 / 11 | -1.934% | -3,90…+0,03% | -1.93 | 3% | 6 | -329 USD |
| H4 kup i sprzedaj naraz · krypto | 56 | 24 / 32 | -1.110% | -3,46…+1,24% | -0.93 | 18% | 24 | -622 USD |
| H5 powrót do średniej · krypto | 15 | 4 / 11 | -0.882% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 20 | 8 / 12 | -2.415% | -6,24…+1,41% | -1.24 | 11% | 8 | -483 USD |
| trend spadkowy | 77 | 26 / 51 | -1.724% | -3,42…-0,03% | -2.0 | 2% | 26 | -1328 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 5 | 0 / 5 | -7.820% | -15,67…+0,03% | -1.95 | 3% | 0 | -391 USD |
| H1 przecięcie średnich · trend spadkowy | 4 | 0 / 4 | -8.422% | -16,89…+0,05% | -1.95 | 3% | 0 | -337 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.998% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 15 | 5 / 10 | -2.059% | -4,28…+0,16% | -1.82 | 3% | 5 | -309 USD |
| H4 kup i sprzedaj naraz · panika | 10 | 5 / 5 | -0.991% | -7,24…+5,26% | -0.31 | 38% | 5 | -99 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 46 | 19 / 27 | -1.136% | -3,69…+1,42% | -0.87 | 19% | 19 | -523 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.903% | -0,73…+2,53% | 1.09 | 86% | 2 | +27 USD |
| H5 powrót do średniej · trend spadkowy | 12 | 2 / 10 | -1.328% | -3,37…+0,72% | -1.27 | 10% | 2 | -159 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 8 | 0 / 8 | -5.970% | -10,27…-1,67% | -2.72 | <1% | 0 | -478 USD |
| koszty | 21 | 0 / 21 | -1.677% | -2,65…-0,70% | -3.38 | <1% | 0 | -352 USD |
| stop | 30 | 0 / 30 | -7.109% | -9,76…-4,46% | -5.27 | <1% | 0 | -2133 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,89…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 2 | +0.192 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 2 | +0.608 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 6 | +0.356 pkt % | 1.49 | nie |
| H3 wybicie 20 świec | opcja | 6 | +3.918 pkt % | 1.57 | nie |
| H4 kup i sprzedaj naraz | CFD | 11 | +0.597 pkt % | 1.22 | nie |
| H4 kup i sprzedaj naraz | kupno | 7 | +0.510 pkt % | 0.87 | nie |
| H4 kup i sprzedaj naraz | opcja | 11 | +7.351 pkt % | 1.4 | nie |
| H5 powrót do średniej | CFD | 2 | +0.703 pkt % | 0 | nie |
| H5 powrót do średniej | kupno | 2 | +0.707 pkt % | 0 | nie |
| H5 powrót do średniej | opcja | 2 | +6.115 pkt % | 0 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49220.8711 | -1.48% (-15 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49220.8711 | -1.61% (-16 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49220.8711 | +0.96% (+10 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1574.85 | -1.01% (-10 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1574.85 | -1.13% (-11 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1574.85 | +0.48% (+5 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.94 | -2.42% (-24 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.94 | -2.54% (-25 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.94 | +1.90% (+19 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8036 | -1.98% (-20 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8036 | -2.11% (-21 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8036 | +1.46% (+15 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 465.61 | -0.59% (-6 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 465.61 | -0.71% (-7 USD) |
| BNB-USD | CFD | spadek | 467.44 | 465.61 | +0.07% (+1 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0488 | -3.11% (-31 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0488 | -3.23% (-32 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0488 | +2.58% (+26 USD) |
- Suma długich w USD: -145

To nie jest porada inwestycyjna.