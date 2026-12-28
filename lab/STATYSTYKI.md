# Laboratorium na papierze: stan na 2026-12-28 06:44 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 303, na zysk: 93, na stratę: 210; pozycji, które były na minusie i zamknęły się na plusie: 90.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 48 | 11 / 37 | -2.967% | -5,44…-0,50% | -2.35 | <1% | 11 | -1424 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 61 | 18 / 43 | -2.820% | -4,62…-1,02% | -3.07 | <1% | 18 | -1720 USD |
| H4 kup i sprzedaj naraz | 146 | 48 / 98 | -2.258% | -3,67…-0,84% | -3.13 | <1% | 45 | -3297 USD |
| H5 powrót do średniej | 45 | 15 / 30 | -1.995% | -3,91…-0,08% | -2.04 | 2% | 15 | -898 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 119 | 47 / 72 | -0.251% | -0,46…-0,05% | -2.41 | <1% | 45 | -299 USD |
| kupno | 65 | 6 / 59 | -1.517% | -1,75…-1,29% | -12.87 | <1% | 6 | -986 USD |
| opcja | 119 | 40 / 79 | -5.123% | -7,34…-2,91% | -4.53 | <1% | 39 | -6097 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 65 | 22 / 43 | -0.517% | -0,75…-0,29% | -4.39 | <1% | 6 | -336 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 303 | 93 / 210 | -2.436% | -3,34…-1,53% | -5.26 | <1% | 90 | -7382 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 54 | 29 / 25 | +0.197% | -0,12…+0,52% | 1.21 | 89% | 27 | +106 USD |
| CFD · wzrost | 65 | 18 / 47 | -0.623% | -0,85…-0,39% | -5.31 | <1% | 18 | -405 USD |
| kupno · wzrost | 65 | 6 / 59 | -1.517% | -1,75…-1,29% | -12.87 | <1% | 6 | -986 USD |
| opcja · spadek | 54 | 25 / 29 | -0.390% | -3,96…+3,18% | -0.21 | 42% | 24 | -211 USD |
| opcja · wzrost | 65 | 15 / 50 | -9.056% | -11,45…-6,66% | -7.41 | <1% | 15 | -5886 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 48 | 11 / 37 | -2.967% | -5,44…-0,50% | -2.35 | <1% | 11 | -1424 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 61 | 18 / 43 | -2.820% | -4,62…-1,02% | -3.07 | <1% | 18 | -1720 USD |
| H4 kup i sprzedaj naraz · krypto | 146 | 48 / 98 | -2.258% | -3,67…-0,84% | -3.13 | <1% | 45 | -3297 USD |
| H5 powrót do średniej · krypto | 45 | 15 / 30 | -1.995% | -3,91…-0,08% | -2.04 | 2% | 15 | -898 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 51 | 17 / 34 | -2.848% | -5,02…-0,67% | -2.57 | <1% | 16 | -1452 USD |
| trend spadkowy | 252 | 76 / 176 | -2.353% | -3,35…-1,35% | -4.61 | <1% | 74 | -5929 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.503% | -9,99…+0,99% | -1.61 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 38 | 8 / 30 | -2.563% | -5,35…+0,23% | -1.8 | 4% | 8 | -974 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.597% | -8,75…-0,45% | -2.17 | 2% | 1 | -368 USD |
| H3 wybicie 20 świec · trend spadkowy | 53 | 17 / 36 | -2.551% | -4,53…-0,57% | -2.53 | <1% | 17 | -1352 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 11 / 17 | -1.907% | -5,07…+1,26% | -1.18 | 12% | 10 | -534 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 118 | 37 / 81 | -2.342% | -3,93…-0,76% | -2.89 | <1% | 35 | -2763 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.005% | -6,91…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 40 | 13 / 27 | -1.994% | -4,08…+0,09% | -1.88 | 3% | 13 | -798 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.748% | -8,47…-3,03% | -4.15 | <1% | 0 | -977 USD |
| koszty | 43 | 0 / 43 | -1.838% | -2,63…-1,05% | -4.58 | <1% | 0 | -791 USD |
| stop | 140 | 0 / 140 | -6.873% | -8,04…-5,71% | -11.59 | <1% | 0 | -9623 USD |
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
| H3 wybicie 20 świec | CFD | 21 | +0.165 pkt % | 0.57 | nie |
| H3 wybicie 20 świec | kupno | 7 | -0.222 pkt % | -0.62 | nie |
| H3 wybicie 20 świec | opcja | 21 | +1.672 pkt % | 0.53 | nie |
| H4 kup i sprzedaj naraz | CFD | 51 | +0.238 pkt % | 1.14 | nie |
| H4 kup i sprzedaj naraz | kupno | 29 | -0.036 pkt % | -0.15 | nie |
| H4 kup i sprzedaj naraz | opcja | 51 | +3.131 pkt % | 1.38 | nie |
| H5 powrót do średniej | CFD | 14 | +0.656 pkt % | 1.83 | nie |
| H5 powrót do średniej | kupno | 9 | +0.930 pkt % | 2.79 | tak |
| H5 powrót do średniej | opcja | 14 | +6.681 pkt % | 1.89 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **bez znaczenia**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H2 RSI odbicie | CFD: **bez znaczenia**
- H2 RSI odbicie | kupno: **bez znaczenia**
- H2 RSI odbicie | opcja: **bez znaczenia**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 48363.8281 | -3.20% (-32 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48363.8281 | -3.36% (-34 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48363.8281 | +2.65% (+26 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1555.7 | -2.21% (-22 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1555.7 | -2.37% (-24 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1555.7 | +1.66% (+17 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.09 | -3.81% (-38 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.09 | -3.96% (-40 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.09 | +3.25% (+32 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7794 | -4.94% (-49 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7794 | -5.10% (-51 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7794 | +4.39% (+44 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 458.74 | -2.06% (-21 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 458.74 | -2.22% (-22 USD) |
| BNB-USD | CFD | spadek | 467.44 | 458.74 | +1.51% (+15 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0476 | -5.51% (-55 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0476 | -5.67% (-57 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0476 | +4.96% (+50 USD) |
- Suma długich w USD: -260

To nie jest porada inwestycyjna.