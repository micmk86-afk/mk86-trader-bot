# Laboratorium na papierze: stan na 2026-12-27 04:11 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 106, na zysk: 36, na stratę: 70; pozycji, które były na minusie i zamknęły się na plusie: 36.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 11 | 0 / 11 | -7.582% | -12,20…-2,97% | -3.22 | <1% | 0 | -834 USD |
| H3 wybicie 20 świec | 19 | 8 / 11 | -1.519% | -3,37…+0,33% | -1.61 | 5% | 8 | -289 USD |
| H4 kup i sprzedaj naraz | 58 | 24 / 34 | -1.228% | -3,52…+1,06% | -1.05 | 15% | 24 | -712 USD |
| H5 powrót do średniej | 18 | 4 / 14 | -1.731% | -3,79…+0,33% | -1.65 | 5% | 4 | -312 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 43 | 18 / 25 | -0.139% | -0,46…+0,18% | -0.85 | 20% | 18 | -60 USD |
| kupno | 20 | 2 / 18 | -1.247% | -1,68…-0,82% | -5.7 | <1% | 2 | -249 USD |
| opcja | 43 | 16 / 27 | -4.272% | -7,75…-0,79% | -2.41 | <1% | 16 | -1837 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 20 | 9 / 11 | -0.247% | -0,68…+0,18% | -1.13 | 13% | 2 | -49 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 106 | 36 / 70 | -2.025% | -3,48…-0,57% | -2.73 | <1% | 36 | -2146 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 23 | 11 / 12 | +0.049% | -0,42…+0,52% | 0.21 | 58% | 11 | +11 USD |
| CFD · wzrost | 20 | 7 / 13 | -0.355% | -0,78…+0,07% | -1.63 | 5% | 7 | -71 USD |
| kupno · wzrost | 20 | 2 / 18 | -1.247% | -1,68…-0,82% | -5.7 | <1% | 2 | -249 USD |
| opcja · spadek | 23 | 9 / 14 | -2.430% | -7,64…+2,78% | -0.91 | 18% | 9 | -559 USD |
| opcja · wzrost | 20 | 7 / 13 | -6.392% | -10,83…-1,96% | -2.82 | <1% | 7 | -1278 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 11 | 0 / 11 | -7.582% | -12,20…-2,97% | -3.22 | <1% | 0 | -834 USD |
| H3 wybicie 20 świec · krypto | 19 | 8 / 11 | -1.519% | -3,37…+0,33% | -1.61 | 5% | 8 | -289 USD |
| H4 kup i sprzedaj naraz · krypto | 58 | 24 / 34 | -1.228% | -3,52…+1,06% | -1.05 | 15% | 24 | -712 USD |
| H5 powrót do średniej · krypto | 18 | 4 / 14 | -1.731% | -3,79…+0,33% | -1.65 | 5% | 4 | -312 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 52 | 19 / 33 | -2.147% | -4,33…+0,04% | -1.93 | 3% | 19 | -1116 USD |
| trend spadkowy | 54 | 17 / 37 | -1.907% | -3,86…+0,05% | -1.91 | 3% | 17 | -1030 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -8.301% | -14,80…-1,80% | -2.5 | <1% | 0 | -581 USD |
| H1 przecięcie średnich · trend spadkowy | 4 | 0 / 4 | -6.325% | -12,96…+0,31% | -1.87 | 3% | 0 | -253 USD |
| H3 wybicie 20 świec · panika | 8 | 5 / 3 | +0.086% | -1,29…+1,47% | 0.12 | 55% | 5 | +7 USD |
| H3 wybicie 20 świec · trend spadkowy | 11 | 3 / 8 | -2.686% | -5,59…+0,22% | -1.81 | 4% | 3 | -295 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 12 / 16 | -1.075% | -4,45…+2,30% | -0.62 | 27% | 12 | -301 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 30 | 12 / 18 | -1.370% | -4,53…+1,78% | -0.85 | 20% | 12 | -411 USD |
| H5 powrót do średniej · panika | 9 | 2 / 7 | -2.681% | -6,09…+0,73% | -1.54 | 6% | 2 | -241 USD |
| H5 powrót do średniej · trend spadkowy | 9 | 2 / 7 | -0.782% | -3,12…+1,56% | -0.66 | 25% | 2 | -70 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 10 | 0 / 10 | -5.694% | -9,31…-2,07% | -3.08 | <1% | 0 | -569 USD |
| koszty | 23 | 0 / 23 | -1.992% | -3,16…-0,83% | -3.35 | <1% | 0 | -458 USD |
| stop | 33 | 0 / 33 | -7.009% | -9,50…-4,52% | -5.52 | <1% | 0 | -2313 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 3 | -0.537 pkt % | -0.74 | nie |
| H1 przecięcie średnich | opcja | 3 | -4.975 pkt % | -0.89 | nie |
| H3 wybicie 20 świec | CFD | 8 | +0.244 pkt % | 0.96 | nie |
| H3 wybicie 20 świec | kupno | 1 | -0.989 pkt % | 0 | nie |
| H3 wybicie 20 świec | opcja | 8 | +2.628 pkt % | 0.99 | nie |
| H4 kup i sprzedaj naraz | CFD | 19 | +0.380 pkt % | 1.17 | nie |
| H4 kup i sprzedaj naraz | kupno | 11 | +0.366 pkt % | 0.86 | nie |
| H4 kup i sprzedaj naraz | opcja | 19 | +5.074 pkt % | 1.47 | nie |
| H5 powrót do średniej | CFD | 4 | +0.382 pkt % | 0.7 | nie |
| H5 powrót do średniej | kupno | 4 | +0.384 pkt % | 0.7 | nie |
| H5 powrót do średniej | opcja | 4 | +3.373 pkt % | 0.71 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49254.8594 | -1.41% (-14 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49254.8594 | -1.54% (-15 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49254.8594 | +0.89% (+9 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1578.4399 | -0.78% (-8 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1578.4399 | -0.91% (-9 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1578.4399 | +0.25% (+3 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.79 | -2.66% (-27 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.79 | -2.79% (-28 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.79 | +2.14% (+21 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8026 | -2.11% (-21 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8026 | -2.23% (-22 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8026 | +1.58% (+16 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 467.08 | -0.28% (-3 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 467.08 | -0.41% (-4 USD) |
| BNB-USD | CFD | spadek | 467.44 | 467.08 | -0.25% (-3 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0484 | -3.84% (-38 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0484 | -3.97% (-40 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0484 | +3.31% (+33 USD) |
- Suma długich w USD: -150

To nie jest porada inwestycyjna.