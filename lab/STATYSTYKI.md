# Laboratorium na papierze: stan na 2026-12-28 00:07 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 241, na zysk: 67, na stratę: 174; pozycji, które były na minusie i zamknęły się na plusie: 64.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 39 | 5 / 34 | -5.066% | -7,31…-2,82% | -4.42 | <1% | 5 | -1976 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 50 | 10 / 40 | -4.106% | -5,79…-2,42% | -4.76 | <1% | 10 | -2053 USD |
| H4 kup i sprzedaj naraz | 115 | 38 / 77 | -2.337% | -3,79…-0,89% | -3.16 | <1% | 35 | -2687 USD |
| H5 powrót do średniej | 34 | 13 / 21 | -1.055% | -2,77…+0,66% | -1.21 | 11% | 13 | -359 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 94 | 34 / 60 | -0.355% | -0,55…-0,16% | -3.5 | <1% | 32 | -333 USD |
| kupno | 53 | 6 / 47 | -1.340% | -1,60…-1,08% | -10.25 | <1% | 6 | -710 USD |
| opcja | 94 | 27 / 67 | -6.461% | -8,57…-4,35% | -6.0 | <1% | 26 | -6074 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 53 | 22 / 31 | -0.340% | -0,60…-0,08% | -2.6 | <1% | 6 | -180 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 241 | 67 / 174 | -2.953% | -3,85…-2,05% | -6.43 | <1% | 64 | -7117 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 41 | 16 / 25 | -0.234% | -0,55…+0,08% | -1.47 | 7% | 14 | -96 USD |
| CFD · wzrost | 53 | 18 / 35 | -0.448% | -0,70…-0,19% | -3.44 | <1% | 18 | -237 USD |
| kupno · wzrost | 53 | 6 / 47 | -1.340% | -1,60…-1,08% | -10.25 | <1% | 6 | -710 USD |
| opcja · spadek | 41 | 12 / 29 | -5.392% | -8,80…-1,98% | -3.1 | <1% | 11 | -2211 USD |
| opcja · wzrost | 53 | 15 / 38 | -7.288% | -9,95…-4,62% | -5.36 | <1% | 15 | -3863 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 39 | 5 / 34 | -5.066% | -7,31…-2,82% | -4.42 | <1% | 5 | -1976 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 50 | 10 / 40 | -4.106% | -5,79…-2,42% | -4.76 | <1% | 10 | -2053 USD |
| H4 kup i sprzedaj naraz · krypto | 115 | 38 / 77 | -2.337% | -3,79…-0,89% | -3.16 | <1% | 35 | -2687 USD |
| H5 powrót do średniej · krypto | 34 | 13 / 21 | -1.055% | -2,77…+0,66% | -1.21 | 11% | 13 | -359 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 46 | 15 / 31 | -3.027% | -5,22…-0,83% | -2.7 | <1% | 14 | -1393 USD |
| trend spadkowy | 195 | 52 / 143 | -2.936% | -3,92…-1,95% | -5.83 | <1% | 50 | -5725 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.503% | -9,96…+0,95% | -1.62 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 29 | 2 / 27 | -5.260% | -7,68…-2,84% | -4.26 | <1% | 2 | -1525 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.529% | -8,60…-0,46% | -2.18 | 1% | 1 | -362 USD |
| H3 wybicie 20 świec · trend spadkowy | 42 | 9 / 33 | -4.025% | -5,90…-2,15% | -4.21 | <1% | 9 | -1691 USD |
| H4 kup i sprzedaj naraz · panika | 23 | 9 / 14 | -2.080% | -5,42…+1,26% | -1.22 | 11% | 8 | -478 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 92 | 29 / 63 | -2.401% | -4,02…-0,79% | -2.91 | <1% | 27 | -2209 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.030% | -6,95…+2,89% | -0.81 | 21% | 2 | -102 USD |
| H5 powrót do średniej · trend spadkowy | 29 | 11 / 18 | -0.887% | -2,74…+0,97% | -0.94 | 17% | 11 | -257 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.604% | -8,24…-2,97% | -4.16 | <1% | 0 | -953 USD |
| koszty | 43 | 0 / 43 | -1.849% | -2,64…-1,06% | -4.6 | <1% | 0 | -795 USD |
| stop | 104 | 0 / 104 | -6.797% | -8,11…-5,48% | -10.13 | <1% | 0 | -7068 USD |
| sygnał | 10 | 0 / 10 | -6.171% | -10,36…-1,98% | -2.89 | <1% | 0 | -617 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 11 | -0.333 pkt % | -1.25 | nie |
| H1 przecięcie średnich | kupno | 5 | -0.164 pkt % | -0.33 | nie |
| H1 przecięcie średnich | opcja | 11 | -3.008 pkt % | -0.91 | nie |
| H2 RSI odbicie | CFD | 1 | +1.241 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.247 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.612 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 19 | -0.285 pkt % | -1.03 | nie |
| H3 wybicie 20 świec | kupno | 10 | -0.725 pkt % | -2.4 | nie |
| H3 wybicie 20 świec | opcja | 19 | -3.585 pkt % | -1.16 | nie |
| H4 kup i sprzedaj naraz | CFD | 36 | +0.202 pkt % | 0.84 | nie |
| H4 kup i sprzedaj naraz | kupno | 20 | +0.137 pkt % | 0.42 | nie |
| H4 kup i sprzedaj naraz | opcja | 36 | +2.692 pkt % | 1.04 | nie |
| H5 powrót do średniej | CFD | 11 | +0.974 pkt % | 3.67 | tak |
| H5 powrót do średniej | kupno | 7 | +1.078 pkt % | 3.76 | tak |
| H5 powrót do średniej | opcja | 11 | +9.646 pkt % | 3.61 | tak |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 49703.9492 | -0.52% (-5 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49703.9492 | -0.67% (-7 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49703.9492 | -0.03% (-0 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1585.86 | -0.32% (-3 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1585.86 | -0.47% (-5 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1585.86 | -0.22% (-2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.33 | -1.78% (-18 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.33 | -1.93% (-19 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.33 | +1.24% (+12 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7985 | -2.62% (-26 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7985 | -2.77% (-28 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7985 | +2.07% (+21 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 467.6 | -0.11% (-1 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 467.6 | -0.25% (-3 USD) |
| BNB-USD | CFD | spadek | 467.17 | 467.6 | -0.44% (-4 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0484 | -3.88% (-39 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0484 | -4.03% (-40 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0484 | +3.33% (+33 USD) |
- Suma długich w USD: -134

To nie jest porada inwestycyjna.