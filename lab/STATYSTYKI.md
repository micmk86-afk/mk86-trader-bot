# Laboratorium na papierze: stan na 2026-12-27 22:09 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 252, na zysk: 70, na stratę: 182; pozycji, które były na minusie i zamknęły się na plusie: 67.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 42 | 5 / 37 | -4.844% | -6,93…-2,75% | -4.54 | <1% | 5 | -2034 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 53 | 10 / 43 | -4.199% | -5,84…-2,56% | -5.01 | <1% | 10 | -2226 USD |
| H4 kup i sprzedaj naraz | 118 | 39 / 79 | -2.454% | -3,89…-1,02% | -3.35 | <1% | 36 | -2896 USD |
| H5 powrót do średniej | 36 | 15 / 21 | -0.614% | -2,35…+1,12% | -0.69 | 25% | 15 | -221 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 98 | 35 / 63 | -0.358% | -0,55…-0,16% | -3.61 | <1% | 33 | -350 USD |
| kupno | 56 | 6 / 50 | -1.367% | -1,61…-1,12% | -10.9 | <1% | 6 | -766 USD |
| opcja | 98 | 29 / 69 | -6.432% | -8,50…-4,36% | -6.09 | <1% | 28 | -6303 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 56 | 22 / 34 | -0.367% | -0,61…-0,12% | -2.93 | <1% | 6 | -206 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 252 | 70 / 182 | -2.944% | -3,82…-2,06% | -6.56 | <1% | 67 | -7419 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 42 | 17 / 25 | -0.203% | -0,51…+0,11% | -1.28 | 10% | 15 | -85 USD |
| CFD · wzrost | 56 | 18 / 38 | -0.474% | -0,72…-0,23% | -3.79 | <1% | 18 | -265 USD |
| kupno · wzrost | 56 | 6 / 50 | -1.367% | -1,61…-1,12% | -10.9 | <1% | 6 | -766 USD |
| opcja · spadek | 42 | 13 / 29 | -4.952% | -8,36…-1,55% | -2.85 | <1% | 12 | -2080 USD |
| opcja · wzrost | 56 | 16 / 40 | -7.541% | -10,10…-4,98% | -5.77 | <1% | 16 | -4223 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 42 | 5 / 37 | -4.844% | -6,93…-2,75% | -4.54 | <1% | 5 | -2034 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 53 | 10 / 43 | -4.199% | -5,84…-2,56% | -5.01 | <1% | 10 | -2226 USD |
| H4 kup i sprzedaj naraz · krypto | 118 | 39 / 79 | -2.454% | -3,89…-1,02% | -3.35 | <1% | 36 | -2896 USD |
| H5 powrót do średniej · krypto | 36 | 15 / 21 | -0.614% | -2,35…+1,12% | -0.69 | 25% | 15 | -221 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 46 | 15 / 31 | -3.039% | -5,25…-0,83% | -2.7 | <1% | 14 | -1398 USD |
| trend spadkowy | 206 | 55 / 151 | -2.923% | -3,88…-1,96% | -5.97 | <1% | 53 | -6021 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.506% | -9,99…+0,98% | -1.61 | 5% | 3 | -451 USD |
| H1 przecięcie średnich · trend spadkowy | 32 | 2 / 30 | -4.950% | -7,15…-2,75% | -4.41 | <1% | 2 | -1584 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.593% | -8,74…-0,45% | -2.17 | 2% | 1 | -367 USD |
| H3 wybicie 20 świec · trend spadkowy | 45 | 9 / 36 | -4.129% | -5,94…-2,32% | -4.47 | <1% | 9 | -1858 USD |
| H4 kup i sprzedaj naraz · panika | 23 | 9 / 14 | -2.087% | -5,44…+1,27% | -1.22 | 11% | 8 | -480 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 95 | 30 / 65 | -2.543% | -4,14…-0,95% | -3.13 | <1% | 28 | -2416 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.003% | -6,91…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 31 | 13 / 18 | -0.390% | -2,27…+1,49% | -0.41 | 34% | 13 | -121 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.750% | -8,47…-3,03% | -4.15 | <1% | 0 | -977 USD |
| koszty | 42 | 0 / 42 | -1.881% | -2,68…-1,08% | -4.6 | <1% | 0 | -790 USD |
| stop | 113 | 0 / 113 | -6.726% | -7,98…-5,47% | -10.53 | <1% | 0 | -7600 USD |
| sygnał | 10 | 0 / 10 | -5.036% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 12 | -0.231 pkt % | -0.85 | nie |
| H1 przecięcie średnich | kupno | 6 | +0.009 pkt % | 0.02 | nie |
| H1 przecięcie średnich | opcja | 12 | -1.708 pkt % | -0.51 | nie |
| H2 RSI odbicie | CFD | 1 | +1.244 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.251 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.716 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 20 | -0.271 pkt % | -1.02 | nie |
| H3 wybicie 20 świec | kupno | 11 | -0.661 pkt % | -2.3 | nie |
| H3 wybicie 20 świec | opcja | 20 | -3.459 pkt % | -1.17 | nie |
| H4 kup i sprzedaj naraz | CFD | 37 | +0.192 pkt % | 0.82 | nie |
| H4 kup i sprzedaj naraz | kupno | 21 | +0.122 pkt % | 0.39 | nie |
| H4 kup i sprzedaj naraz | opcja | 37 | +2.598 pkt % | 1.03 | nie |
| H5 powrót do średniej | CFD | 12 | +1.073 pkt % | 4.1 | tak |
| H5 powrót do średniej | kupno | 7 | +1.078 pkt % | 3.74 | tak |
| H5 powrót do średniej | opcja | 12 | +11.202 pkt % | 3.98 | tak |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49628.3008 | -0.67% (-7 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49628.3008 | -0.81% (-8 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49628.3008 | +0.12% (+1 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1584.5601 | -0.39% (-4 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1584.5601 | -0.54% (-5 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1584.5601 | -0.15% (-2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.23 | -1.95% (-19 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.23 | -2.09% (-21 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.23 | +1.40% (+14 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.798 | -2.67% (-27 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.798 | -2.82% (-28 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.798 | +2.12% (+21 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 466.67 | -0.36% (-4 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 466.67 | -0.51% (-5 USD) |
| BNB-USD | CFD | spadek | 467.44 | 466.67 | -0.18% (-2 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0484 | -3.86% (-39 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0484 | -4.01% (-40 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0484 | +3.31% (+33 USD) |
- Suma długich w USD: -141

To nie jest porada inwestycyjna.