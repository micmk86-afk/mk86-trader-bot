# Laboratorium na papierze: stan na 2026-12-27 17:16 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 188, na zysk: 63, na stratę: 125; pozycji, które były na minusie i zamknęły się na plusie: 60.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 28 | 2 / 26 | -5.333% | -7,85…-2,82% | -4.15 | <1% | 2 | -1493 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 35 | 10 / 25 | -3.156% | -5,00…-1,31% | -3.36 | <1% | 10 | -1105 USD |
| H4 kup i sprzedaj naraz | 92 | 39 / 53 | -1.217% | -2,82…+0,38% | -1.49 | 7% | 36 | -1120 USD |
| H5 powrót do średniej | 30 | 11 / 19 | -0.544% | -2,45…+1,36% | -0.56 | 29% | 11 | -163 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 74 | 32 / 42 | -0.166% | -0,39…+0,06% | -1.45 | 7% | 30 | -123 USD |
| kupno | 40 | 5 / 35 | -1.122% | -1,41…-0,83% | -7.64 | <1% | 5 | -449 USD |
| opcja | 74 | 26 / 48 | -4.529% | -6,96…-2,10% | -3.65 | <1% | 25 | -3352 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 40 | 21 / 19 | -0.122% | -0,41…+0,17% | -0.83 | 20% | 5 | -49 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 188 | 63 / 125 | -2.087% | -3,09…-1,08% | -4.08 | <1% | 60 | -3923 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 34 | 15 / 19 | -0.090% | -0,44…+0,26% | -0.5 | 31% | 13 | -30 USD |
| CFD · wzrost | 40 | 17 / 23 | -0.230% | -0,52…+0,06% | -1.58 | 6% | 17 | -92 USD |
| kupno · wzrost | 40 | 5 / 35 | -1.122% | -1,41…-0,83% | -7.64 | <1% | 5 | -449 USD |
| opcja · spadek | 34 | 11 / 23 | -3.798% | -7,73…+0,13% | -1.89 | 3% | 10 | -1291 USD |
| opcja · wzrost | 40 | 15 / 25 | -5.150% | -8,20…-2,10% | -3.31 | <1% | 15 | -2060 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 28 | 2 / 26 | -5.333% | -7,85…-2,82% | -4.15 | <1% | 2 | -1493 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 35 | 10 / 25 | -3.156% | -5,00…-1,31% | -3.36 | <1% | 10 | -1105 USD |
| H4 kup i sprzedaj naraz · krypto | 92 | 39 / 53 | -1.217% | -2,82…+0,38% | -1.49 | 7% | 36 | -1120 USD |
| H5 powrót do średniej · krypto | 30 | 11 / 19 | -0.544% | -2,45…+1,36% | -0.56 | 29% | 11 | -163 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 35 | 12 / 23 | -2.823% | -5,41…-0,24% | -2.14 | 2% | 11 | -988 USD |
| trend spadkowy | 153 | 51 / 102 | -1.918% | -3,00…-0,84% | -3.48 | <1% | 49 | -2935 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.790% | -13,89…-1,69% | -2.5 | <1% | 0 | -545 USD |
| H1 przecięcie średnich · trend spadkowy | 21 | 2 / 19 | -4.514% | -7,19…-1,84% | -3.31 | <1% | 2 | -948 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 5 | 1 / 4 | -3.618% | -8,35…+1,11% | -1.5 | 7% | 1 | -181 USD |
| H3 wybicie 20 świec · trend spadkowy | 30 | 9 / 21 | -3.079% | -5,11…-1,05% | -2.97 | <1% | 9 | -924 USD |
| H4 kup i sprzedaj naraz · panika | 18 | 9 / 9 | -0.891% | -4,73…+2,95% | -0.45 | 33% | 8 | -160 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 74 | 30 / 44 | -1.297% | -3,06…+0,47% | -1.44 | 7% | 28 | -960 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.027% | -6,94…+2,88% | -0.81 | 21% | 2 | -101 USD |
| H5 powrót do średniej · trend spadkowy | 25 | 9 / 16 | -0.247% | -2,34…+1,85% | -0.23 | 41% | 9 | -62 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.703% | -8,63…-2,77% | -3.82 | <1% | 0 | -798 USD |
| koszty | 42 | 0 / 42 | -1.892% | -2,69…-1,09% | -4.62 | <1% | 0 | -795 USD |
| stop | 62 | 0 / 62 | -6.688% | -8,38…-4,99% | -7.72 | <1% | 0 | -4147 USD |
| sygnał | 7 | 0 / 7 | -6.265% | -11,55…-0,98% | -2.33 | <1% | 0 | -439 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 8 | -0.388 pkt % | -1.24 | nie |
| H1 przecięcie średnich | kupno | 3 | -0.477 pkt % | -0.62 | nie |
| H1 przecięcie średnich | opcja | 8 | -4.009 pkt % | -1.02 | nie |
| H2 RSI odbicie | CFD | 1 | +1.241 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.247 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.679 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 15 | +0.062 pkt % | 0.2 | nie |
| H3 wybicie 20 świec | kupno | 5 | -0.346 pkt % | -0.82 | nie |
| H3 wybicie 20 świec | opcja | 15 | +0.164 pkt % | 0.05 | nie |
| H4 kup i sprzedaj naraz | CFD | 31 | +0.351 pkt % | 1.45 | nie |
| H4 kup i sprzedaj naraz | kupno | 18 | +0.300 pkt % | 0.93 | nie |
| H4 kup i sprzedaj naraz | opcja | 31 | +4.316 pkt % | 1.67 | nie |
| H5 powrót do średniej | CFD | 9 | +0.886 pkt % | 3.56 | tak |
| H5 powrót do średniej | kupno | 7 | +0.696 pkt % | 2.5 | tak |
| H5 powrót do średniej | opcja | 9 | +10.119 pkt % | 3.53 | tak |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 49865.2891 | -0.20% (-2 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49865.2891 | -0.34% (-3 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49865.2891 | -0.34% (-3 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1594.15 | +0.20% (+2 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1594.15 | +0.06% (+1 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1594.15 | -0.74% (-7 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.57 | -1.39% (-14 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.57 | -1.53% (-15 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.57 | +0.85% (+8 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8015 | -2.25% (-23 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8015 | -2.39% (-24 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8015 | +1.71% (+17 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 470.19 | +0.45% (+4 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 470.19 | +0.30% (+3 USD) |
| BNB-USD | CFD | spadek | 467.17 | 470.19 | -0.99% (-10 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0485 | -3.74% (-37 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0485 | -3.88% (-39 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0485 | +3.20% (+32 USD) |
- Suma długich w USD: -110

To nie jest porada inwestycyjna.