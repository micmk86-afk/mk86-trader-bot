# Laboratorium na papierze: stan na 2026-12-28 05:45 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 299, na zysk: 89, na stratę: 210; pozycji, które były na minusie i zamknęły się na plusie: 86.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 48 | 11 / 37 | -2.967% | -5,44…-0,50% | -2.35 | <1% | 11 | -1424 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 57 | 14 / 43 | -3.270% | -5,13…-1,41% | -3.44 | <1% | 14 | -1864 USD |
| H4 kup i sprzedaj naraz | 146 | 48 / 98 | -2.259% | -3,67…-0,84% | -3.13 | <1% | 45 | -3298 USD |
| H5 powrót do średniej | 45 | 15 / 30 | -1.995% | -3,91…-0,08% | -2.04 | 2% | 15 | -898 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 117 | 45 / 72 | -0.269% | -0,48…-0,06% | -2.56 | <1% | 43 | -315 USD |
| kupno | 65 | 6 / 59 | -1.517% | -1,75…-1,29% | -12.87 | <1% | 6 | -986 USD |
| opcja | 117 | 38 / 79 | -5.321% | -7,56…-3,08% | -4.66 | <1% | 37 | -6225 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 65 | 22 / 43 | -0.517% | -0,75…-0,29% | -4.39 | <1% | 6 | -336 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 299 | 89 / 210 | -2.517% | -3,43…-1,60% | -5.39 | <1% | 86 | -7526 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 52 | 27 / 25 | +0.173% | -0,16…+0,50% | 1.03 | 85% | 25 | +90 USD |
| CFD · wzrost | 65 | 18 / 47 | -0.623% | -0,85…-0,39% | -5.31 | <1% | 18 | -405 USD |
| kupno · wzrost | 65 | 6 / 59 | -1.517% | -1,75…-1,29% | -12.87 | <1% | 6 | -986 USD |
| opcja · spadek | 52 | 23 / 29 | -0.650% | -4,34…+3,04% | -0.35 | 36% | 22 | -338 USD |
| opcja · wzrost | 65 | 15 / 50 | -9.057% | -11,45…-6,66% | -7.41 | <1% | 15 | -5887 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 48 | 11 / 37 | -2.967% | -5,44…-0,50% | -2.35 | <1% | 11 | -1424 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 57 | 14 / 43 | -3.270% | -5,13…-1,41% | -3.44 | <1% | 14 | -1864 USD |
| H4 kup i sprzedaj naraz · krypto | 146 | 48 / 98 | -2.259% | -3,67…-0,84% | -3.13 | <1% | 45 | -3298 USD |
| H5 powrót do średniej · krypto | 45 | 15 / 30 | -1.995% | -3,91…-0,08% | -2.04 | 2% | 15 | -898 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 51 | 17 / 34 | -2.848% | -5,02…-0,67% | -2.57 | <1% | 16 | -1452 USD |
| trend spadkowy | 248 | 72 / 176 | -2.449% | -3,46…-1,44% | -4.75 | <1% | 70 | -6074 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.503% | -9,99…+0,99% | -1.61 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 38 | 8 / 30 | -2.563% | -5,35…+0,23% | -1.8 | 4% | 8 | -974 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.597% | -8,75…-0,45% | -2.17 | 2% | 1 | -368 USD |
| H3 wybicie 20 świec · trend spadkowy | 49 | 13 / 36 | -3.053% | -5,12…-0,99% | -2.9 | <1% | 13 | -1496 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 11 / 17 | -1.907% | -5,07…+1,26% | -1.18 | 12% | 10 | -534 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 118 | 37 / 81 | -2.343% | -3,93…-0,76% | -2.89 | <1% | 35 | -2764 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.005% | -6,91…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 40 | 13 / 27 | -1.994% | -4,08…+0,09% | -1.88 | 3% | 13 | -798 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.748% | -8,47…-3,03% | -4.15 | <1% | 0 | -977 USD |
| koszty | 43 | 0 / 43 | -1.838% | -2,63…-1,05% | -4.58 | <1% | 0 | -791 USD |
| stop | 140 | 0 / 140 | -6.874% | -8,04…-5,71% | -11.59 | <1% | 0 | -9624 USD |
| sygnał | 10 | 0 / 10 | -5.035% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 18 | +0.139 pkt % | 0.53 | nie |
| H1 przecięcie średnich | kupno | 10 | +0.161 pkt % | 0.55 | nie |
| H1 przecięcie średnich | opcja | 18 | +2.331 pkt % | 0.75 | nie |
| H2 RSI odbicie | CFD | 1 | +1.244 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.251 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.649 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 19 | -0.047 pkt % | -0.16 | nie |
| H3 wybicie 20 świec | kupno | 9 | -0.396 pkt % | -1.33 | nie |
| H3 wybicie 20 świec | opcja | 19 | -0.614 pkt % | -0.19 | nie |
| H4 kup i sprzedaj naraz | CFD | 54 | +0.269 pkt % | 1.33 | nie |
| H4 kup i sprzedaj naraz | kupno | 31 | -0.047 pkt % | -0.21 | nie |
| H4 kup i sprzedaj naraz | opcja | 54 | +3.411 pkt % | 1.56 | nie |
| H5 powrót do średniej | CFD | 15 | +0.584 pkt % | 1.71 | nie |
| H5 powrót do średniej | kupno | 10 | +0.795 pkt % | 2.43 | tak |
| H5 powrót do średniej | opcja | 15 | +6.032 pkt % | 1.8 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 48296.1797 | -3.34% (-33 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48296.1797 | -3.49% (-35 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48296.1797 | +2.78% (+28 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1556.83 | -2.14% (-21 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1556.83 | -2.30% (-23 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1556.83 | +1.59% (+16 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.19 | -3.64% (-36 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.19 | -3.80% (-38 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.19 | +3.09% (+31 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7791 | -4.98% (-50 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7791 | -5.13% (-51 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7791 | +4.42% (+44 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 458.8 | -2.05% (-20 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 458.8 | -2.20% (-22 USD) |
| BNB-USD | CFD | spadek | 467.44 | 458.8 | +1.49% (+15 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0475 | -5.67% (-57 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0475 | -5.83% (-58 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0475 | +5.12% (+51 USD) |
- Suma długich w USD: -261

To nie jest porada inwestycyjna.