# Laboratorium na papierze: stan na 2026-12-27 21:35 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 241, na zysk: 68, na stratę: 173; pozycji, które były na minusie i zamknęły się na plusie: 65.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 42 | 5 / 37 | -4.844% | -6,93…-2,75% | -4.54 | <1% | 5 | -2034 USD |
| H2 RSI odbicie | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec | 50 | 10 / 40 | -4.032% | -5,69…-2,38% | -4.77 | <1% | 10 | -2016 USD |
| H4 kup i sprzedaj naraz | 112 | 39 / 73 | -2.209% | -3,67…-0,74% | -2.96 | <1% | 36 | -2474 USD |
| H5 powrót do średniej | 34 | 13 / 21 | -0.895% | -2,67…+0,88% | -0.99 | 16% | 13 | -304 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 94 | 34 / 60 | -0.338% | -0,54…-0,14% | -3.36 | <1% | 32 | -318 USD |
| kupno | 53 | 6 / 47 | -1.315% | -1,57…-1,06% | -10.21 | <1% | 6 | -697 USD |
| opcja | 94 | 28 / 66 | -6.230% | -8,33…-4,13% | -5.81 | <1% | 27 | -5856 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 53 | 22 / 31 | -0.315% | -0,57…-0,06% | -2.45 | <1% | 6 | -167 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 241 | 68 / 173 | -2.851% | -3,74…-1,96% | -6.26 | <1% | 65 | -6871 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 41 | 16 / 25 | -0.229% | -0,54…+0,09% | -1.43 | 8% | 14 | -94 USD |
| CFD · wzrost | 53 | 18 / 35 | -0.422% | -0,67…-0,17% | -3.29 | <1% | 18 | -224 USD |
| kupno · wzrost | 53 | 6 / 47 | -1.315% | -1,57…-1,06% | -10.21 | <1% | 6 | -697 USD |
| opcja · spadek | 41 | 12 / 29 | -5.255% | -8,69…-1,82% | -3.0 | <1% | 11 | -2155 USD |
| opcja · wzrost | 53 | 16 / 37 | -6.984% | -9,61…-4,36% | -5.21 | <1% | 16 | -3702 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 42 | 5 / 37 | -4.844% | -6,93…-2,75% | -4.54 | <1% | 5 | -2034 USD |
| H2 RSI odbicie · krypto | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · krypto | 50 | 10 / 40 | -4.032% | -5,69…-2,38% | -4.77 | <1% | 10 | -2016 USD |
| H4 kup i sprzedaj naraz · krypto | 112 | 39 / 73 | -2.209% | -3,67…-0,74% | -2.96 | <1% | 36 | -2474 USD |
| H5 powrót do średniej · krypto | 34 | 13 / 21 | -0.895% | -2,67…+0,88% | -0.99 | 16% | 13 | -304 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 46 | 15 / 31 | -3.017% | -5,22…-0,82% | -2.69 | <1% | 14 | -1388 USD |
| trend spadkowy | 195 | 53 / 142 | -2.812% | -3,79…-1,84% | -5.65 | <1% | 51 | -5483 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 10 | 3 / 7 | -4.505% | -9,99…+0,98% | -1.61 | 5% | 3 | -450 USD |
| H1 przecięcie średnich · trend spadkowy | 32 | 2 / 30 | -4.950% | -7,15…-2,75% | -4.41 | <1% | 2 | -1584 USD |
| H2 RSI odbicie · trend spadkowy | 3 | 1 / 2 | -1.405% | -3,51…+0,70% | -1.31 | 10% | 1 | -42 USD |
| H3 wybicie 20 świec · panika | 8 | 1 / 7 | -4.462% | -8,45…-0,48% | -2.2 | 1% | 1 | -357 USD |
| H3 wybicie 20 świec · trend spadkowy | 42 | 9 / 33 | -3.950% | -5,79…-2,11% | -4.21 | <1% | 9 | -1659 USD |
| H4 kup i sprzedaj naraz · panika | 23 | 9 / 14 | -2.087% | -5,44…+1,27% | -1.22 | 11% | 8 | -480 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 89 | 30 / 59 | -2.241% | -3,88…-0,60% | -2.68 | <1% | 28 | -1994 USD |
| H5 powrót do średniej · panika | 5 | 2 / 3 | -2.004% | -6,91…+2,90% | -0.8 | 21% | 2 | -100 USD |
| H5 powrót do średniej · trend spadkowy | 29 | 11 / 18 | -0.703% | -2,63…+1,23% | -0.72 | 24% | 11 | -204 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 14 | 0 / 14 | -5.729% | -8,68…-2,78% | -3.81 | <1% | 0 | -802 USD |
| koszty | 42 | 0 / 42 | -1.881% | -2,68…-1,08% | -4.6 | <1% | 0 | -790 USD |
| stop | 107 | 0 / 107 | -6.677% | -7,95…-5,40% | -10.27 | <1% | 0 | -7144 USD |
| sygnał | 10 | 0 / 10 | -5.036% | -8,88…-1,19% | -2.57 | <1% | 0 | -504 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 13 | -0.214 pkt % | -0.86 | nie |
| H1 przecięcie średnich | kupno | 7 | +0.005 pkt % | 0.01 | nie |
| H1 przecięcie średnich | opcja | 13 | -1.504 pkt % | -0.49 | nie |
| H2 RSI odbicie | CFD | 1 | +1.244 pkt % | 0 | nie |
| H2 RSI odbicie | kupno | 1 | +1.251 pkt % | 0 | nie |
| H2 RSI odbicie | opcja | 1 | +10.715 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 20 | -0.146 pkt % | -0.55 | nie |
| H3 wybicie 20 świec | kupno | 10 | -0.561 pkt % | -1.75 | nie |
| H3 wybicie 20 świec | opcja | 20 | -2.120 pkt % | -0.71 | nie |
| H4 kup i sprzedaj naraz | CFD | 35 | +0.220 pkt % | 0.89 | nie |
| H4 kup i sprzedaj naraz | kupno | 19 | +0.167 pkt % | 0.48 | nie |
| H4 kup i sprzedaj naraz | opcja | 35 | +2.902 pkt % | 1.09 | nie |
| H5 powrót do średniej | CFD | 10 | +0.945 pkt % | 3.26 | tak |
| H5 powrót do średniej | kupno | 6 | +1.054 pkt % | 3.1 | tak |
| H5 powrót do średniej | opcja | 10 | +10.289 pkt % | 3.22 | tak |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49736.1094 | -0.45% (-4 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49736.1094 | -0.59% (-6 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49736.1094 | -0.10% (-1 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1588.79 | -0.13% (-1 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1588.79 | -0.27% (-3 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1588.79 | -0.42% (-4 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.41 | -1.65% (-17 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.41 | -1.80% (-18 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.41 | +1.11% (+11 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7991 | -2.53% (-25 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7991 | -2.68% (-27 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7991 | +1.99% (+20 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 467.6 | -0.17% (-2 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 467.6 | -0.31% (-3 USD) |
| BNB-USD | CFD | spadek | 467.44 | 467.6 | -0.38% (-4 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0485 | -3.66% (-37 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0485 | -3.81% (-38 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0485 | +3.12% (+31 USD) |
- Suma długich w USD: -127

To nie jest porada inwestycyjna.