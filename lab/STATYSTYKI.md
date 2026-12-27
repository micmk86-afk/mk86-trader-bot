# Laboratorium na papierze: stan na 2026-12-27 20:16 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 201, na zysk: 63, na stratę: 138; pozycji, które były na minusie i zamknęły się na plusie: 61.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 33 | 5 / 28 | -4.796% | -7,24…-2,35% | -3.84 | <1% | 5 | -1583 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.406% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 35 | 10 / 25 | -3.155% | -5,00…-1,31% | -3.36 | <1% | 10 | -1104 USD |
| H4 kup i sprzedaj naraz | 100 | 38 / 62 | -1.726% | -3,28…-0,17% | -2.18 | 1% | 36 | -1726 USD |
| H5 powrót do średniej | 30 | 9 / 21 | -1.633% | -3,45…+0,18% | -1.76 | 4% | 9 | -490 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 80 | 32 / 48 | -0.241% | -0,45…-0,03% | -2.21 | 1% | 30 | -193 USD |
| kupno | 41 | 6 / 35 | -1.090% | -1,38…-0,80% | -7.42 | <1% | 6 | -447 USD |
| opcja | 80 | 25 / 55 | -5.381% | -7,67…-3,09% | -4.6 | <1% | 25 | -4305 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 41 | 22 / 19 | -0.090% | -0,38…+0,20% | -0.61 | 27% | 6 | -37 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 201 | 63 / 138 | -2.460% | -3,43…-1,49% | -4.95 | <1% | 61 | -4944 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 39 | 14 / 25 | -0.285% | -0,61…+0,04% | -1.75 | 4% | 12 | -111 USD |
| CFD · wzrost | 41 | 18 / 23 | -0.198% | -0,48…+0,09% | -1.36 | 9% | 18 | -81 USD |
| kupno · wzrost | 41 | 6 / 35 | -1.090% | -1,38…-0,80% | -7.42 | <1% | 6 | -447 USD |
| opcja · spadek | 39 | 10 / 29 | -5.964% | -9,45…-2,48% | -3.35 | <1% | 9 | -2326 USD |
| opcja · wzrost | 41 | 15 / 26 | -4.826% | -7,87…-1,79% | -3.11 | <1% | 16 | -1979 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 33 | 5 / 28 | -4.796% | -7,24…-2,35% | -3.84 | <1% | 5 | -1583 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.406% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 35 | 10 / 25 | -3.155% | -5,00…-1,31% | -3.36 | <1% | 10 | -1104 USD |
| H4 kup i sprzedaj naraz · krypto | 100 | 38 / 62 | -1.726% | -3,28…-0,17% | -2.18 | 1% | 36 | -1726 USD |
| H5 powrót do średniej · krypto | 30 | 9 / 21 | -1.633% | -3,45…+0,18% | -1.76 | 4% | 9 | -490 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 40 | 15 / 25 | -2.594% | -4,99…-0,20% | -2.13 | 2% | 14 | -1038 USD |
| trend spadkowy | 161 | 48 / 113 | -2.427% | -3,49…-1,36% | -4.47 | <1% | 47 | -3907 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.509% | -9,96…+0,94% | -1.62 | 5% | 3 | -451 USD |
| H1 przecięcie średnich · trend spadkowy | 23 | 2 / 21 | -4.921% | -7,60…-2,24% | -3.6 | <1% | 2 | -1132 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.406% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 5 | 1 / 4 | -3.616% | -8,34…+1,11% | -1.5 | 7% | 1 | -181 USD |
| H3 wybicie 20 świec · trend spadkowy | 30 | 9 / 21 | -3.078% | -5,11…-1,05% | -2.97 | <1% | 9 | -923 USD |
| H4 kup i sprzedaj naraz · panika | 20 | 9 / 11 | -1.523% | -5,17…+2,13% | -0.82 | 21% | 8 | -305 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 80 | 29 / 51 | -1.776% | -3,50…-0,05% | -2.02 | 2% | 28 | -1421 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.026% | -6,93…+2,88% | -0.81 | 21% | 2 | -101 USD |
| H5 powrót do średniej · trend spadkowy | 25 | 7 / 18 | -1.555% | -3,55…+0,44% | -1.53 | 6% | 7 | -389 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.702% | -8,63…-2,77% | -3.82 | <1% | 0 | -798 USD |
| koszty | 42 | 0 / 42 | -1.892% | -2,69…-1,09% | -4.62 | <1% | 0 | -795 USD |
| stop | 74 | 0 / 74 | -6.886% | -8,44…-5,33% | -8.66 | <1% | 0 | -5096 USD |
| sygnał | 7 | 0 / 7 | -6.265% | -11,55…-0,98% | -2.33 | <1% | 0 | -439 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 11 | -0.354 pkt % | -1.35 | nie |
| H1 przecięcie średnich | kupno | 5 | -0.212 pkt % | -0.43 | nie |
| H1 przecięcie średnich | opcja | 11 | -3.126 pkt % | -0.95 | nie |
| H2 RSI odbicie | CFD | 1 | +1.241 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.247 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.676 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 15 | +0.062 pkt % | 0.2 | nie |
| H3 wybicie 20 świec | kupno | 5 | -0.346 pkt % | -0.82 | nie |
| H3 wybicie 20 świec | opcja | 15 | +0.166 pkt % | 0.05 | nie |
| H4 kup i sprzedaj naraz | CFD | 34 | +0.379 pkt % | 1.66 | nie |
| H4 kup i sprzedaj naraz | kupno | 17 | +0.443 pkt % | 1.43 | nie |
| H4 kup i sprzedaj naraz | opcja | 34 | +4.651 pkt % | 1.92 | nie |
| H5 powrót do średniej | CFD | 6 | +0.853 pkt % | 2.61 | tak |
| H5 powrót do średniej | kupno | 4 | +0.843 pkt % | 1.78 | nie |
| H5 powrót do średniej | opcja | 6 | +8.892 pkt % | 2.56 | tak |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 50165.8203 | +0.40% (+4 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 50165.8203 | +0.26% (+3 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 50165.8203 | -0.95% (-10 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1606.26 | +0.96% (+10 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1606.26 | +0.82% (+8 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1606.26 | -1.51% (-15 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 61.06 | -0.59% (-6 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 61.06 | -0.74% (-7 USD) |
| SOL-USD | CFD | spadek | 61.3 | 61.06 | +0.05% (+0 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8061 | -1.69% (-17 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8061 | -1.84% (-18 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8061 | +1.15% (+11 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 471.53 | +0.73% (+7 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 471.53 | +0.59% (+6 USD) |
| BNB-USD | CFD | spadek | 467.17 | 471.53 | -1.28% (-13 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.049 | -2.69% (-27 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.049 | -2.83% (-28 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.049 | +2.14% (+21 USD) |
- Suma długich w USD: -70

To nie jest porada inwestycyjna.