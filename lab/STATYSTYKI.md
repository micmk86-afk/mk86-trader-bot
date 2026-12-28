# Laboratorium na papierze: stan na 2026-12-28 02:29 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 265, na zysk: 79, na stratę: 186; pozycji, które były na minusie i zamknęły się na plusie: 76.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 42 | 5 / 37 | -4.841% | -6,93…-2,75% | -4.54 | <1% | 5 | -2033 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 53 | 10 / 43 | -4.198% | -5,84…-2,56% | -5.01 | <1% | 10 | -2225 USD |
| H4 kup i sprzedaj naraz | 128 | 48 / 80 | -1.522% | -3,01…-0,04% | -2.01 | 2% | 45 | -1948 USD |
| H5 powrót do średniej | 39 | 15 / 24 | -1.147% | -2,98…+0,69% | -1.22 | 11% | 15 | -447 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 104 | 40 / 64 | -0.267% | -0,47…-0,06% | -2.57 | <1% | 38 | -278 USD |
| kupno | 57 | 6 / 51 | -1.385% | -1,63…-1,14% | -11.12 | <1% | 6 | -789 USD |
| opcja | 104 | 33 / 71 | -5.411% | -7,61…-3,21% | -4.82 | <1% | 32 | -5628 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 57 | 22 / 35 | -0.385% | -0,63…-0,14% | -3.09 | <1% | 6 | -219 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 265 | 79 / 186 | -2.527% | -3,44…-1,61% | -5.43 | <1% | 76 | -6695 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 47 | 22 / 25 | +0.005% | -0,32…+0,33% | 0.03 | 51% | 20 | +2 USD |
| CFD · wzrost | 57 | 18 / 39 | -0.492% | -0,73…-0,25% | -3.97 | <1% | 18 | -280 USD |
| kupno · wzrost | 57 | 6 / 51 | -1.385% | -1,63…-1,14% | -11.12 | <1% | 6 | -789 USD |
| opcja · spadek | 47 | 18 / 29 | -2.596% | -6,23…+1,04% | -1.4 | 8% | 17 | -1220 USD |
| opcja · wzrost | 57 | 15 / 42 | -7.733% | -10,28…-5,19% | -5.96 | <1% | 15 | -4408 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 42 | 5 / 37 | -4.841% | -6,93…-2,75% | -4.54 | <1% | 5 | -2033 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 53 | 10 / 43 | -4.198% | -5,84…-2,56% | -5.01 | <1% | 10 | -2225 USD |
| H4 kup i sprzedaj naraz · krypto | 128 | 48 / 80 | -1.522% | -3,01…-0,04% | -2.01 | 2% | 45 | -1948 USD |
| H5 powrót do średniej · krypto | 39 | 15 / 24 | -1.147% | -2,98…+0,69% | -1.22 | 11% | 15 | -447 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 48 | 17 / 31 | -2.592% | -4,83…-0,36% | -2.27 | 1% | 16 | -1244 USD |
| trend spadkowy | 217 | 62 / 155 | -2.512% | -3,51…-1,51% | -4.93 | <1% | 60 | -5451 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.503% | -9,99…+0,99% | -1.61 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 32 | 2 / 30 | -4.946% | -7,14…-2,75% | -4.41 | <1% | 2 | -1583 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.413% | -3,53…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.597% | -8,75…-0,45% | -2.17 | 2% | 1 | -368 USD |
| H3 wybicie 20 świec · trend spadkowy | 45 | 9 / 36 | -4.127% | -5,93…-2,32% | -4.48 | <1% | 9 | -1857 USD |
| H4 kup i sprzedaj naraz · panika | 25 | 11 / 14 | -1.302% | -4,64…+2,03% | -0.77 | 22% | 10 | -326 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 103 | 37 / 66 | -1.575% | -3,24…+0,09% | -1.85 | 3% | 35 | -1622 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.005% | -6,91…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 34 | 13 / 21 | -1.021% | -3,03…+0,98% | -1.0 | 16% | 13 | -347 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 17 | 0 / 17 | -5.748% | -8,47…-3,03% | -4.15 | <1% | 0 | -977 USD |
| koszty | 43 | 0 / 43 | -1.838% | -2,63…-1,05% | -4.58 | <1% | 0 | -791 USD |
| stop | 116 | 0 / 116 | -6.744% | -7,99…-5,50% | -10.65 | <1% | 0 | -7822 USD |
| sygnał | 10 | 0 / 10 | -5.035% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 16 | -0.075 pkt % | -0.34 | nie |
| H1 przecięcie średnich | kupno | 10 | +0.161 pkt % | 0.55 | nie |
| H1 przecięcie średnich | opcja | 16 | -0.089 pkt % | -0.03 | nie |
| H2 RSI odbicie | CFD | 1 | +1.244 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.251 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.649 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 17 | -0.296 pkt % | -1.01 | nie |
| H3 wybicie 20 świec | kupno | 9 | -0.853 pkt % | -3.3 | nie |
| H3 wybicie 20 świec | opcja | 17 | -3.846 pkt % | -1.17 | nie |
| H4 kup i sprzedaj naraz | CFD | 45 | +0.444 pkt % | 1.93 | nie |
| H4 kup i sprzedaj naraz | kupno | 23 | +0.107 pkt % | 0.37 | nie |
| H4 kup i sprzedaj naraz | opcja | 45 | +5.326 pkt % | 2.16 | tak |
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
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 48761.7617 | -2.40% (-24 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48761.7617 | -2.55% (-26 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48761.7617 | +1.85% (+19 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1564.09 | -1.68% (-17 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1564.09 | -1.83% (-18 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1564.09 | +1.13% (+11 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.38 | -3.33% (-33 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.38 | -3.48% (-35 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.38 | +2.78% (+28 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7836 | -4.43% (-44 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7836 | -4.58% (-46 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7836 | +3.88% (+39 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 461.95 | -1.37% (-14 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 461.95 | -1.53% (-15 USD) |
| BNB-USD | CFD | spadek | 467.44 | 461.95 | +0.82% (+8 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0479 | -4.96% (-50 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0479 | -5.11% (-51 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0479 | +4.41% (+44 USD) |
- Suma długich w USD: -224

To nie jest porada inwestycyjna.