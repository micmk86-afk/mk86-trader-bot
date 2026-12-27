# Laboratorium na papierze: stan na 2026-12-27 18:18 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 194, na zysk: 60, na stratę: 134; pozycji, które były na minusie i zamknęły się na plusie: 57.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 28 | 2 / 26 | -5.331% | -7,85…-2,81% | -4.15 | <1% | 2 | -1493 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.407% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 35 | 10 / 25 | -3.153% | -4,99…-1,31% | -3.36 | <1% | 10 | -1103 USD |
| H4 kup i sprzedaj naraz | 98 | 38 / 60 | -1.609% | -3,17…-0,05% | -2.02 | 2% | 35 | -1577 USD |
| H5 powrót do średniej | 30 | 9 / 21 | -1.634% | -3,45…+0,18% | -1.77 | 4% | 9 | -490 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 77 | 31 / 46 | -0.235% | -0,45…-0,02% | -2.13 | 2% | 29 | -181 USD |
| kupno | 40 | 5 / 35 | -1.122% | -1,41…-0,83% | -7.64 | <1% | 5 | -449 USD |
| opcja | 77 | 24 / 53 | -5.293% | -7,62…-2,96% | -4.46 | <1% | 23 | -4076 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 40 | 21 / 19 | -0.122% | -0,41…+0,17% | -0.83 | 20% | 5 | -49 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 194 | 60 / 134 | -2.425% | -3,41…-1,44% | -4.83 | <1% | 57 | -4705 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 37 | 14 / 23 | -0.240% | -0,57…+0,09% | -1.42 | 8% | 12 | -89 USD |
| CFD · wzrost | 40 | 17 / 23 | -0.230% | -0,52…+0,06% | -1.58 | 6% | 17 | -92 USD |
| kupno · wzrost | 40 | 5 / 35 | -1.122% | -1,41…-0,83% | -7.64 | <1% | 5 | -449 USD |
| opcja · spadek | 37 | 10 / 27 | -5.445% | -9,05…-1,84% | -2.96 | <1% | 9 | -2015 USD |
| opcja · wzrost | 40 | 14 / 26 | -5.152% | -8,20…-2,11% | -3.32 | <1% | 14 | -2061 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 28 | 2 / 26 | -5.331% | -7,85…-2,81% | -4.15 | <1% | 2 | -1493 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.407% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 35 | 10 / 25 | -3.153% | -4,99…-1,31% | -3.36 | <1% | 10 | -1103 USD |
| H4 kup i sprzedaj naraz · krypto | 98 | 38 / 60 | -1.609% | -3,17…-0,05% | -2.02 | 2% | 35 | -1577 USD |
| H5 powrót do średniej · krypto | 30 | 9 / 21 | -1.634% | -3,45…+0,18% | -1.77 | 4% | 9 | -490 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 37 | 12 / 25 | -3.059% | -5,57…-0,55% | -2.39 | <1% | 11 | -1132 USD |
| trend spadkowy | 157 | 48 / 109 | -2.276% | -3,34…-1,21% | -4.19 | <1% | 46 | -3574 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.790% | -13,89…-1,69% | -2.5 | <1% | 0 | -545 USD |
| H1 przecięcie średnich · trend spadkowy | 21 | 2 / 19 | -4.511% | -7,18…-1,84% | -3.31 | <1% | 2 | -947 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.407% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 5 | 1 / 4 | -3.615% | -8,34…+1,11% | -1.5 | 7% | 1 | -181 USD |
| H3 wybicie 20 świec · trend spadkowy | 30 | 9 / 21 | -3.076% | -5,10…-1,05% | -2.98 | <1% | 9 | -923 USD |
| H4 kup i sprzedaj naraz · panika | 20 | 9 / 11 | -1.523% | -5,17…+2,13% | -0.82 | 21% | 8 | -305 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 78 | 29 / 49 | -1.631% | -3,37…+0,11% | -1.84 | 3% | 27 | -1272 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.024% | -6,93…+2,88% | -0.81 | 21% | 2 | -101 USD |
| H5 powrót do średniej · trend spadkowy | 25 | 7 / 18 | -1.556% | -3,55…+0,43% | -1.53 | 6% | 7 | -389 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.701% | -8,63…-2,77% | -3.82 | <1% | 0 | -798 USD |
| koszty | 43 | 0 / 43 | -1.849% | -2,64…-1,06% | -4.6 | <1% | 0 | -795 USD |
| stop | 70 | 0 / 70 | -6.801% | -8,39…-5,21% | -8.37 | <1% | 0 | -4761 USD |
| sygnał | 7 | 0 / 7 | -6.264% | -11,54…-0,98% | -2.33 | <1% | 0 | -439 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 9 | -0.398 pkt % | -1.44 | nie |
| H1 przecięcie średnich | kupno | 4 | -0.475 pkt % | -0.87 | nie |
| H1 przecięcie średnich | opcja | 9 | -4.480 pkt % | -1.29 | nie |
| H2 RSI odbicie | CFD | 1 | +1.241 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.247 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.664 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 15 | +0.062 pkt % | 0.2 | nie |
| H3 wybicie 20 świec | kupno | 5 | -0.346 pkt % | -0.82 | nie |
| H3 wybicie 20 świec | opcja | 15 | +0.169 pkt % | 0.05 | nie |
| H4 kup i sprzedaj naraz | CFD | 34 | +0.337 pkt % | 1.41 | nie |
| H4 kup i sprzedaj naraz | kupno | 18 | +0.300 pkt % | 0.93 | nie |
| H4 kup i sprzedaj naraz | opcja | 34 | +4.121 pkt % | 1.63 | nie |
| H5 powrót do średniej | CFD | 9 | +0.735 pkt % | 3.2 | tak |
| H5 powrót do średniej | kupno | 7 | +0.696 pkt % | 2.5 | tak |
| H5 powrót do średniej | opcja | 9 | +7.655 pkt % | 3.19 | tak |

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
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 50149.3086 | +0.37% (+4 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 50149.3086 | +0.23% (+2 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 50149.3086 | -0.91% (-9 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1608.85 | +1.12% (+11 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1608.85 | +0.98% (+10 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1608.85 | -1.67% (-17 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.96 | -0.75% (-8 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.96 | -0.90% (-9 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.96 | +0.21% (+2 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8062 | -1.68% (-17 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8062 | -1.82% (-18 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8062 | +1.14% (+11 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 471.14 | +0.65% (+6 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 471.14 | +0.51% (+5 USD) |
| BNB-USD | CFD | spadek | 467.17 | 471.14 | -1.19% (-12 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.049 | -2.59% (-26 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.049 | -2.73% (-27 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.049 | +2.05% (+20 USD) |
- Suma długich w USD: -70

To nie jest porada inwestycyjna.