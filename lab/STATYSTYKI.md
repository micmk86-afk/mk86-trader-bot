# Laboratorium na papierze: stan na 2026-12-27 03:08 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 102, na zysk: 34, na stratę: 68; pozycji, które były na minusie i zamknęły się na plusie: 34.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 9 | 0 / 9 | -8.087% | -13,48…-2,69% | -2.94 | <1% | 0 | -728 USD |
| H3 wybicie 20 świec | 17 | 6 / 11 | -1.932% | -3,90…+0,03% | -1.93 | 3% | 6 | -328 USD |
| H4 kup i sprzedaj naraz | 58 | 24 / 34 | -1.252% | -3,54…+1,04% | -1.07 | 14% | 24 | -726 USD |
| H5 powrót do średniej | 18 | 4 / 14 | -1.731% | -3,79…+0,33% | -1.65 | 5% | 4 | -312 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 41 | 17 / 24 | -0.158% | -0,49…+0,18% | -0.92 | 18% | 17 | -65 USD |
| kupno | 20 | 2 / 18 | -1.247% | -1,68…-0,82% | -5.7 | <1% | 2 | -249 USD |
| opcja | 41 | 15 / 26 | -4.341% | -7,96…-0,72% | -2.35 | <1% | 15 | -1780 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 20 | 9 / 11 | -0.247% | -0,68…+0,18% | -1.13 | 13% | 2 | -49 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 102 | 34 / 68 | -2.053% | -3,55…-0,55% | -2.68 | <1% | 34 | -2094 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 21 | 10 / 11 | +0.031% | -0,48…+0,54% | 0.12 | 55% | 10 | +6 USD |
| CFD · wzrost | 20 | 7 / 13 | -0.355% | -0,78…+0,07% | -1.63 | 5% | 7 | -71 USD |
| kupno · wzrost | 20 | 2 / 18 | -1.247% | -1,68…-0,82% | -5.7 | <1% | 2 | -249 USD |
| opcja · spadek | 21 | 8 / 13 | -2.387% | -8,04…+3,27% | -0.83 | 20% | 8 | -501 USD |
| opcja · wzrost | 20 | 7 / 13 | -6.392% | -10,83…-1,96% | -2.82 | <1% | 7 | -1278 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 9 | 0 / 9 | -8.087% | -13,48…-2,69% | -2.94 | <1% | 0 | -728 USD |
| H3 wybicie 20 świec · krypto | 17 | 6 / 11 | -1.932% | -3,90…+0,03% | -1.93 | 3% | 6 | -328 USD |
| H4 kup i sprzedaj naraz · krypto | 58 | 24 / 34 | -1.252% | -3,54…+1,04% | -1.07 | 14% | 24 | -726 USD |
| H5 powrót do średniej · krypto | 18 | 4 / 14 | -1.731% | -3,79…+0,33% | -1.65 | 5% | 4 | -312 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 50 | 17 / 33 | -2.312% | -4,57…-0,05% | -2.01 | 2% | 17 | -1156 USD |
| trend spadkowy | 52 | 17 / 35 | -1.803% | -3,81…+0,21% | -1.76 | 4% | 17 | -938 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -8.301% | -14,80…-1,80% | -2.5 | <1% | 0 | -581 USD |
| H1 przecięcie średnich · trend spadkowy | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · panika | 6 | 3 / 3 | -0.548% | -1,91…+0,81% | -0.79 | 21% | 3 | -33 USD |
| H3 wybicie 20 świec · trend spadkowy | 11 | 3 / 8 | -2.686% | -5,59…+0,22% | -1.81 | 4% | 3 | -295 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 12 / 16 | -1.075% | -4,45…+2,30% | -0.62 | 27% | 12 | -301 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 30 | 12 / 18 | -1.416% | -4,59…+1,75% | -0.88 | 19% | 12 | -425 USD |
| H5 powrót do średniej · panika | 9 | 2 / 7 | -2.681% | -6,09…+0,73% | -1.54 | 6% | 2 | -241 USD |
| H5 powrót do średniej · trend spadkowy | 9 | 2 / 7 | -0.782% | -3,12…+1,56% | -0.66 | 25% | 2 | -70 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 10 | 0 / 10 | -5.832% | -9,50…-2,16% | -3.11 | <1% | 0 | -583 USD |
| koszty | 21 | 0 / 21 | -1.676% | -2,65…-0,70% | -3.38 | <1% | 0 | -352 USD |
| stop | 33 | 0 / 33 | -7.009% | -9,50…-4,52% | -5.52 | <1% | 0 | -2313 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 2 | +0.192 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 2 | +0.608 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 6 | +0.356 pkt % | 1.49 | nie |
| H3 wybicie 20 świec | opcja | 6 | +3.921 pkt % | 1.57 | nie |
| H4 kup i sprzedaj naraz | CFD | 14 | +0.532 pkt % | 1.32 | nie |
| H4 kup i sprzedaj naraz | kupno | 8 | +0.608 pkt % | 1.17 | nie |
| H4 kup i sprzedaj naraz | opcja | 14 | +6.630 pkt % | 1.55 | nie |
| H5 powrót do średniej | CFD | 3 | -0.030 pkt % | -0.06 | nie |
| H5 powrót do średniej | kupno | 3 | -0.030 pkt % | -0.06 | nie |
| H5 powrót do średniej | opcja | 3 | -0.504 pkt % | -0.13 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49177.3398 | -1.57% (-16 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49177.3398 | -1.70% (-17 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49177.3398 | +1.04% (+10 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1575.23 | -0.98% (-10 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1575.23 | -1.11% (-11 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1575.23 | +0.46% (+5 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.51 | -3.12% (-31 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.51 | -3.25% (-32 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.51 | +2.59% (+26 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7984 | -2.62% (-26 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7984 | -2.75% (-27 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7984 | +2.09% (+21 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 465.71 | -0.57% (-6 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 465.71 | -0.70% (-7 USD) |
| BNB-USD | CFD | spadek | 467.44 | 465.71 | +0.04% (+0 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0483 | -4.04% (-40 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0483 | -4.17% (-42 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0483 | +3.51% (+35 USD) |
- Suma długich w USD: -168

To nie jest porada inwestycyjna.