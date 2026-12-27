# Laboratorium na papierze: stan na 2026-12-27 20:54 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 207, na zysk: 64, na stratę: 143; pozycji, które były na minusie i zamknęły się na plusie: 61.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 36 | 5 / 31 | -4.561% | -6,82…-2,31% | -3.96 | <1% | 5 | -1642 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 38 | 10 / 28 | -3.286% | -5,04…-1,53% | -3.67 | <1% | 10 | -1249 USD |
| H4 kup i sprzedaj naraz | 100 | 39 / 61 | -1.718% | -3,27…-0,17% | -2.17 | 2% | 36 | -1718 USD |
| H5 powrót do średniej | 30 | 9 / 21 | -1.595% | -3,40…+0,21% | -1.73 | 4% | 9 | -478 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 82 | 32 / 50 | -0.249% | -0,46…-0,04% | -2.34 | <1% | 30 | -205 USD |
| kupno | 43 | 6 / 37 | -1.109% | -1,39…-0,83% | -7.87 | <1% | 6 | -477 USD |
| opcja | 82 | 26 / 56 | -5.424% | -7,67…-3,18% | -4.74 | <1% | 25 | -4448 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 43 | 22 / 21 | -0.109% | -0,39…+0,17% | -0.78 | 22% | 6 | -47 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 207 | 64 / 143 | -2.478% | -3,43…-1,53% | -5.12 | <1% | 61 | -5130 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 39 | 14 / 25 | -0.285% | -0,60…+0,04% | -1.74 | 4% | 12 | -111 USD |
| CFD · wzrost | 43 | 18 / 25 | -0.217% | -0,49…+0,06% | -1.55 | 6% | 18 | -94 USD |
| kupno · wzrost | 43 | 6 / 37 | -1.109% | -1,39…-0,83% | -7.87 | <1% | 6 | -477 USD |
| opcja · spadek | 39 | 10 / 29 | -5.926% | -9,41…-2,44% | -3.34 | <1% | 9 | -2311 USD |
| opcja · wzrost | 43 | 16 / 27 | -4.969% | -7,89…-2,05% | -3.34 | <1% | 16 | -2137 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 36 | 5 / 31 | -4.561% | -6,82…-2,31% | -3.96 | <1% | 5 | -1642 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 38 | 10 / 28 | -3.286% | -5,04…-1,53% | -3.67 | <1% | 10 | -1249 USD |
| H4 kup i sprzedaj naraz · krypto | 100 | 39 / 61 | -1.718% | -3,27…-0,17% | -2.17 | 2% | 36 | -1718 USD |
| H5 powrót do średniej · krypto | 30 | 9 / 21 | -1.595% | -3,40…+0,21% | -1.73 | 4% | 9 | -478 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 40 | 15 / 25 | -2.584% | -4,98…-0,18% | -2.11 | 2% | 14 | -1034 USD |
| trend spadkowy | 167 | 49 / 118 | -2.453% | -3,48…-1,42% | -4.66 | <1% | 47 | -4096 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.506% | -9,99…+0,98% | -1.61 | 5% | 3 | -451 USD |
| H1 przecięcie średnich · trend spadkowy | 26 | 2 / 24 | -4.583% | -6,97…-2,20% | -3.77 | <1% | 2 | -1191 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 5 | 1 / 4 | -3.599% | -8,29…+1,09% | -1.5 | 7% | 1 | -180 USD |
| H3 wybicie 20 świec · trend spadkowy | 33 | 9 / 24 | -3.238% | -5,16…-1,32% | -3.31 | <1% | 9 | -1069 USD |
| H4 kup i sprzedaj naraz · panika | 20 | 9 / 11 | -1.515% | -5,18…+2,15% | -0.81 | 21% | 8 | -303 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 80 | 30 / 50 | -1.769% | -3,49…-0,05% | -2.01 | 2% | 28 | -1415 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.003% | -6,90…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 25 | 7 / 18 | -1.513% | -3,49…+0,46% | -1.5 | 7% | 7 | -378 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.728% | -8,68…-2,78% | -3.81 | <1% | 0 | -802 USD |
| koszty | 42 | 0 / 42 | -1.881% | -2,68…-1,08% | -4.6 | <1% | 0 | -790 USD |
| stop | 77 | 0 / 77 | -6.790% | -8,30…-5,28% | -8.81 | <1% | 0 | -5228 USD |
| sygnał | 10 | 0 / 10 | -5.036% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 12 | -0.223 pkt % | -0.82 | nie |
| H1 przecięcie średnich | kupno | 6 | +0.025 pkt % | 0.05 | nie |
| H1 przecięcie średnich | opcja | 12 | -1.560 pkt % | -0.47 | nie |
| H2 RSI odbicie | CFD | 1 | +1.244 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.251 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.716 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 15 | +0.065 pkt % | 0.22 | nie |
| H3 wybicie 20 świec | kupno | 5 | -0.342 pkt % | -0.8 | nie |
| H3 wybicie 20 świec | opcja | 15 | +0.199 pkt % | 0.06 | nie |
| H4 kup i sprzedaj naraz | CFD | 34 | +0.379 pkt % | 1.66 | nie |
| H4 kup i sprzedaj naraz | kupno | 17 | +0.443 pkt % | 1.43 | nie |
| H4 kup i sprzedaj naraz | opcja | 34 | +4.672 pkt % | 1.93 | nie |
| H5 powrót do średniej | CFD | 6 | +0.859 pkt % | 2.61 | tak |
| H5 powrót do średniej | kupno | 4 | +0.847 pkt % | 1.77 | nie |
| H5 powrót do średniej | opcja | 6 | +9.067 pkt % | 2.6 | tak |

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
| BTC-USD | kupno | wzrost | 49860.25 | 50165.8203 | +0.41% (+4 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 50165.8203 | +0.27% (+3 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 50165.8203 | -0.96% (-10 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1606.26 | +0.97% (+10 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1606.26 | +0.83% (+8 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1606.26 | -1.52% (-15 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 61.06 | -0.59% (-6 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 61.06 | -0.74% (-7 USD) |
| SOL-USD | CFD | spadek | 61.3 | 61.06 | +0.05% (+0 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8061 | -1.68% (-17 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8061 | -1.82% (-18 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8061 | +1.13% (+11 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 471.53 | +0.67% (+7 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 471.53 | +0.53% (+5 USD) |
| BNB-USD | CFD | spadek | 467.44 | 471.53 | -1.22% (-12 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.049 | -2.69% (-27 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.049 | -2.83% (-28 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.049 | +2.14% (+21 USD) |
- Suma długich w USD: -70

To nie jest porada inwestycyjna.