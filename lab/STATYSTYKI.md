# Laboratorium na papierze: stan na 2026-12-28 01:36 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 252, na zysk: 75, na stratę: 177; pozycji, które były na minusie i zamknęły się na plusie: 72.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 39 | 5 / 34 | -5.066% | -7,31…-2,82% | -4.42 | <1% | 5 | -1976 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 50 | 10 / 40 | -4.106% | -5,79…-2,42% | -4.76 | <1% | 10 | -2053 USD |
| H4 kup i sprzedaj naraz | 126 | 46 / 80 | -1.738% | -3,21…-0,27% | -2.32 | 1% | 43 | -2190 USD |
| H5 powrót do średniej | 34 | 13 / 21 | -1.055% | -2,77…+0,66% | -1.21 | 11% | 13 | -359 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 99 | 38 / 61 | -0.284% | -0,49…-0,08% | -2.71 | <1% | 36 | -281 USD |
| kupno | 54 | 6 / 48 | -1.357% | -1,61…-1,10% | -10.49 | <1% | 6 | -733 USD |
| opcja | 99 | 31 / 68 | -5.663% | -7,87…-3,45% | -5.02 | <1% | 30 | -5606 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 54 | 22 / 32 | -0.357% | -0,61…-0,10% | -2.76 | <1% | 6 | -193 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 252 | 75 / 177 | -2.627% | -3,55…-1,70% | -5.58 | <1% | 72 | -6620 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 45 | 20 / 25 | -0.068% | -0,39…+0,26% | -0.41 | 34% | 18 | -30 USD |
| CFD · wzrost | 54 | 18 / 36 | -0.464% | -0,72…-0,21% | -3.6 | <1% | 18 | -251 USD |
| kupno · wzrost | 54 | 6 / 48 | -1.357% | -1,61…-1,10% | -10.49 | <1% | 6 | -733 USD |
| opcja · spadek | 45 | 16 / 29 | -3.464% | -7,07…+0,15% | -1.88 | 3% | 15 | -1559 USD |
| opcja · wzrost | 54 | 15 / 39 | -7.496% | -10,14…-4,85% | -5.55 | <1% | 15 | -4048 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 39 | 5 / 34 | -5.066% | -7,31…-2,82% | -4.42 | <1% | 5 | -1976 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 50 | 10 / 40 | -4.106% | -5,79…-2,42% | -4.76 | <1% | 10 | -2053 USD |
| H4 kup i sprzedaj naraz · krypto | 126 | 46 / 80 | -1.738% | -3,21…-0,27% | -2.32 | 1% | 43 | -2190 USD |
| H5 powrót do średniej · krypto | 34 | 13 / 21 | -1.055% | -2,77…+0,66% | -1.21 | 11% | 13 | -359 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 48 | 17 / 31 | -2.599% | -4,81…-0,39% | -2.3 | 1% | 16 | -1247 USD |
| trend spadkowy | 204 | 58 / 146 | -2.634% | -3,65…-1,62% | -5.08 | <1% | 56 | -5373 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.503% | -9,96…+0,95% | -1.62 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 29 | 2 / 27 | -5.260% | -7,68…-2,84% | -4.26 | <1% | 2 | -1525 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.529% | -8,60…-0,46% | -2.18 | 1% | 1 | -362 USD |
| H3 wybicie 20 świec · trend spadkowy | 42 | 9 / 33 | -4.025% | -5,90…-2,15% | -4.21 | <1% | 9 | -1691 USD |
| H4 kup i sprzedaj naraz · panika | 25 | 11 / 14 | -1.333% | -4,63…+1,97% | -0.79 | 21% | 10 | -333 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 101 | 35 / 66 | -1.839% | -3,49…-0,19% | -2.18 | 1% | 33 | -1857 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.030% | -6,95…+2,89% | -0.81 | 21% | 2 | -102 USD |
| H5 powrót do średniej · trend spadkowy | 29 | 11 / 18 | -0.887% | -2,74…+0,97% | -0.94 | 17% | 11 | -257 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.604% | -8,24…-2,97% | -4.16 | <1% | 0 | -953 USD |
| koszty | 43 | 0 / 43 | -1.849% | -2,64…-1,06% | -4.6 | <1% | 0 | -795 USD |
| stop | 107 | 0 / 107 | -6.812% | -8,12…-5,51% | -10.25 | <1% | 0 | -7289 USD |
| sygnał | 10 | 0 / 10 | -6.171% | -10,36…-1,98% | -2.89 | <1% | 0 | -617 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 15 | -0.138 pkt % | -0.63 | nie |
| H1 przecięcie średnich | kupno | 9 | +0.085 pkt % | 0.28 | nie |
| H1 przecięcie średnich | opcja | 15 | -0.825 pkt % | -0.32 | nie |
| H2 RSI odbicie | CFD | 1 | +1.241 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.247 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.612 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 18 | -0.258 pkt % | -0.88 | nie |
| H3 wybicie 20 świec | kupno | 10 | -0.725 pkt % | -2.4 | nie |
| H3 wybicie 20 świec | opcja | 18 | -3.352 pkt % | -1.03 | nie |
| H4 kup i sprzedaj naraz | CFD | 47 | +0.329 pkt % | 1.48 | nie |
| H4 kup i sprzedaj naraz | kupno | 25 | +0.157 pkt % | 0.59 | nie |
| H4 kup i sprzedaj naraz | opcja | 47 | +4.140 pkt % | 1.74 | nie |
| H5 powrót do średniej | CFD | 12 | +1.041 pkt % | 4.14 | tak |
| H5 powrót do średniej | kupno | 8 | +1.167 pkt % | 4.42 | tak |
| H5 powrót do średniej | opcja | 12 | +10.376 pkt % | 4.08 | tak |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 49176.6992 | -1.58% (-16 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49176.6992 | -1.73% (-17 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49176.6992 | +1.03% (+10 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1575.0 | -1.01% (-10 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1575.0 | -1.16% (-12 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1575.0 | +0.46% (+5 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.75 | -2.73% (-27 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.75 | -2.88% (-29 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.75 | +2.18% (+22 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7893 | -3.74% (-37 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7893 | -3.89% (-39 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7893 | +3.19% (+32 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 464.67 | -0.74% (-7 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 464.67 | -0.89% (-9 USD) |
| BNB-USD | CFD | spadek | 467.17 | 464.67 | +0.19% (+2 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0481 | -4.48% (-45 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0481 | -4.63% (-46 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0481 | +3.93% (+39 USD) |
- Suma długich w USD: -185

To nie jest porada inwestycyjna.