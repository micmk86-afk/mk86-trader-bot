# Laboratorium na papierze: stan na 2026-12-28 04:41 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 284, na zysk: 83, na stratę: 201; pozycji, które były na minusie i zamknęły się na plusie: 80.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 44 | 7 / 37 | -4.068% | -6,42…-1,72% | -3.39 | <1% | 7 | -1790 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 55 | 12 / 43 | -3.602% | -5,46…-1,75% | -3.8 | <1% | 12 | -1981 USD |
| H4 kup i sprzedaj naraz | 143 | 48 / 95 | -2.140% | -3,56…-0,72% | -2.95 | <1% | 45 | -3060 USD |
| H5 powrót do średniej | 39 | 15 / 24 | -1.147% | -2,98…+0,69% | -1.22 | 11% | 15 | -447 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 111 | 42 / 69 | -0.285% | -0,49…-0,08% | -2.73 | <1% | 40 | -317 USD |
| kupno | 62 | 6 / 56 | -1.469% | -1,71…-1,23% | -12.22 | <1% | 6 | -911 USD |
| opcja | 111 | 35 / 76 | -5.489% | -7,72…-3,25% | -4.81 | <1% | 34 | -6093 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 62 | 22 / 40 | -0.469% | -0,70…-0,23% | -3.9 | <1% | 6 | -291 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 284 | 83 / 201 | -2.578% | -3,50…-1,66% | -5.5 | <1% | 80 | -7321 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 49 | 24 / 25 | +0.082% | -0,25…+0,41% | 0.48 | 68% | 22 | +40 USD |
| CFD · wzrost | 62 | 18 / 44 | -0.576% | -0,81…-0,34% | -4.81 | <1% | 18 | -357 USD |
| kupno · wzrost | 62 | 6 / 56 | -1.469% | -1,71…-1,23% | -12.22 | <1% | 6 | -911 USD |
| opcja · spadek | 49 | 20 / 29 | -1.574% | -5,33…+2,18% | -0.82 | 21% | 19 | -771 USD |
| opcja · wzrost | 62 | 15 / 47 | -8.583% | -11,03…-6,13% | -6.87 | <1% | 15 | -5321 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 44 | 7 / 37 | -4.068% | -6,42…-1,72% | -3.39 | <1% | 7 | -1790 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 55 | 12 / 43 | -3.602% | -5,46…-1,75% | -3.8 | <1% | 12 | -1981 USD |
| H4 kup i sprzedaj naraz · krypto | 143 | 48 / 95 | -2.140% | -3,56…-0,72% | -2.95 | <1% | 45 | -3060 USD |
| H5 powrót do średniej · krypto | 39 | 15 / 24 | -1.147% | -2,98…+0,69% | -1.22 | 11% | 15 | -447 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 51 | 17 / 34 | -2.848% | -5,02…-0,67% | -2.57 | <1% | 16 | -1452 USD |
| trend spadkowy | 233 | 66 / 167 | -2.519% | -3,54…-1,50% | -4.86 | <1% | 64 | -5868 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.503% | -9,99…+0,99% | -1.61 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 34 | 4 / 30 | -3.940% | -6,56…-1,32% | -2.94 | <1% | 4 | -1340 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.597% | -8,75…-0,45% | -2.17 | 2% | 1 | -368 USD |
| H3 wybicie 20 świec · trend spadkowy | 47 | 11 / 36 | -3.433% | -5,50…-1,36% | -3.25 | <1% | 11 | -1613 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 11 / 17 | -1.907% | -5,07…+1,26% | -1.18 | 12% | 10 | -534 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 115 | 37 / 78 | -2.196% | -3,80…-0,60% | -2.69 | <1% | 35 | -2526 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.005% | -6,91…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 34 | 13 / 21 | -1.021% | -3,03…+0,98% | -1.0 | 16% | 13 | -347 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.748% | -8,47…-3,03% | -4.15 | <1% | 0 | -977 USD |
| koszty | 43 | 0 / 43 | -1.838% | -2,63…-1,05% | -4.58 | <1% | 0 | -791 USD |
| stop | 131 | 0 / 131 | -6.820% | -8,01…-5,63% | -11.25 | <1% | 0 | -8935 USD |
| sygnał | 10 | 0 / 10 | -5.035% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 17 | +0.107 pkt % | 0.39 | nie |
| H1 przecięcie średnich | kupno | 10 | +0.161 pkt % | 0.55 | nie |
| H1 przecięcie średnich | opcja | 17 | +2.141 pkt % | 0.65 | nie |
| H2 RSI odbicie | CFD | 1 | +1.244 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.251 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.649 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 18 | +0.066 pkt % | 0.23 | nie |
| H3 wybicie 20 świec | kupno | 9 | -0.396 pkt % | -1.33 | nie |
| H3 wybicie 20 świec | opcja | 18 | +0.579 pkt % | 0.18 | nie |
| H4 kup i sprzedaj naraz | CFD | 53 | +0.287 pkt % | 1.39 | nie |
| H4 kup i sprzedaj naraz | kupno | 30 | -0.027 pkt % | -0.12 | nie |
| H4 kup i sprzedaj naraz | opcja | 53 | +3.558 pkt % | 1.6 | nie |
| H5 powrót do średniej | CFD | 14 | +0.656 pkt % | 1.83 | nie |
| H5 powrót do średniej | kupno | 9 | +0.930 pkt % | 2.79 | tak |
| H5 powrót do średniej | opcja | 14 | +6.681 pkt % | 1.89 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 48549.4297 | -2.83% (-28 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48549.4297 | -2.98% (-30 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48549.4297 | +2.28% (+23 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1563.38 | -1.73% (-17 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1563.38 | -1.88% (-19 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1563.38 | +1.18% (+12 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.33 | -3.41% (-34 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.33 | -3.57% (-36 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.33 | +2.86% (+29 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.782 | -4.62% (-46 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.782 | -4.78% (-48 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.782 | +4.07% (+41 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 460.79 | -1.62% (-16 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 460.79 | -1.78% (-18 USD) |
| BNB-USD | CFD | spadek | 467.44 | 460.79 | +1.07% (+11 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0477 | -5.29% (-53 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0477 | -5.45% (-54 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0477 | +4.74% (+47 USD) |
- Suma długich w USD: -238

To nie jest porada inwestycyjna.