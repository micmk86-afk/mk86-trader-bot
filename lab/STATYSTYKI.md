# Laboratorium na papierze: stan na 2026-12-27 07:54 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 119, na zysk: 41, na stratę: 78; pozycji, które były na minusie i zamknęły się na plusie: 38.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 11 | 0 / 11 | -7.583% | -12,20…-2,97% | -3.22 | <1% | 0 | -834 USD |
| H3 wybicie 20 świec | 23 | 8 / 15 | -2.496% | -4,56…-0,43% | -2.37 | <1% | 8 | -574 USD |
| H4 kup i sprzedaj naraz | 64 | 27 / 37 | -1.248% | -3,33…+0,83% | -1.18 | 12% | 24 | -799 USD |
| H5 powrót do średniej | 21 | 6 / 15 | -1.237% | -3,11…+0,63% | -1.3 | 10% | 6 | -260 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 49 | 21 / 28 | -0.146% | -0,43…+0,14% | -0.99 | 16% | 19 | -72 USD |
| kupno | 21 | 2 / 19 | -1.203% | -1,62…-0,79% | -5.65 | <1% | 2 | -253 USD |
| opcja | 49 | 18 / 31 | -4.372% | -7,49…-1,25% | -2.75 | <1% | 17 | -2142 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 21 | 10 / 11 | -0.203% | -0,62…+0,21% | -0.96 | 17% | 2 | -43 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 119 | 41 / 78 | -2.073% | -3,40…-0,74% | -3.05 | <1% | 38 | -2466 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 28 | 13 / 15 | -0.022% | -0,42…+0,38% | -0.11 | 46% | 11 | -6 USD |
| CFD · wzrost | 21 | 8 / 13 | -0.311% | -0,73…+0,10% | -1.47 | 7% | 8 | -65 USD |
| kupno · wzrost | 21 | 2 / 19 | -1.203% | -1,62…-0,79% | -5.65 | <1% | 2 | -253 USD |
| opcja · spadek | 28 | 10 / 18 | -3.263% | -7,67…+1,14% | -1.45 | 7% | 9 | -914 USD |
| opcja · wzrost | 21 | 8 / 13 | -5.850% | -10,20…-1,50% | -2.64 | <1% | 8 | -1229 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 11 | 0 / 11 | -7.583% | -12,20…-2,97% | -3.22 | <1% | 0 | -834 USD |
| H3 wybicie 20 świec · krypto | 23 | 8 / 15 | -2.496% | -4,56…-0,43% | -2.37 | <1% | 8 | -574 USD |
| H4 kup i sprzedaj naraz · krypto | 64 | 27 / 37 | -1.248% | -3,33…+0,83% | -1.18 | 12% | 24 | -799 USD |
| H5 powrót do średniej · krypto | 21 | 6 / 15 | -1.237% | -3,11…+0,63% | -1.3 | 10% | 6 | -260 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 22 | 9 / 13 | -2.258% | -5,74…+1,22% | -1.27 | 10% | 8 | -497 USD |
| trend spadkowy | 97 | 32 / 65 | -2.031% | -3,47…-0,59% | -2.76 | <1% | 30 | -1970 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 5 | 0 / 5 | -7.820% | -15,67…+0,03% | -1.95 | 3% | 0 | -391 USD |
| H1 przecięcie średnich · trend spadkowy | 6 | 0 / 6 | -7.385% | -13,46…-1,30% | -2.38 | <1% | 0 | -443 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.997% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 21 | 7 / 14 | -2.639% | -4,89…-0,39% | -2.3 | 1% | 7 | -554 USD |
| H4 kup i sprzedaj naraz · panika | 12 | 6 / 6 | -0.940% | -6,11…+4,23% | -0.36 | 36% | 5 | -113 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 52 | 21 / 31 | -1.319% | -3,61…+0,97% | -1.13 | 13% | 19 | -686 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.904% | -0,73…+2,54% | 1.09 | 86% | 2 | +27 USD |
| H5 powrót do średniej · trend spadkowy | 18 | 4 / 14 | -1.593% | -3,73…+0,54% | -1.46 | 7% | 4 | -287 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 12 | 0 / 12 | -5.791% | -9,05…-2,53% | -3.48 | <1% | 0 | -695 USD |
| koszty | 27 | 0 / 27 | -2.054% | -3,13…-0,97% | -3.73 | <1% | 0 | -555 USD |
| stop | 35 | 0 / 35 | -7.060% | -9,47…-4,65% | -5.75 | <1% | 0 | -2471 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 3 | -0.537 pkt % | -0.74 | nie |
| H1 przecięcie średnich | opcja | 3 | -4.977 pkt % | -0.89 | nie |
| H3 wybicie 20 świec | CFD | 8 | +0.149 pkt % | 0.55 | nie |
| H3 wybicie 20 świec | kupno | 1 | -0.989 pkt % | 0 | nie |
| H3 wybicie 20 świec | opcja | 8 | +1.553 pkt % | 0.56 | nie |
| H4 kup i sprzedaj naraz | CFD | 21 | +0.470 pkt % | 1.58 | nie |
| H4 kup i sprzedaj naraz | kupno | 11 | +0.166 pkt % | 0.39 | nie |
| H4 kup i sprzedaj naraz | opcja | 21 | +5.953 pkt % | 1.88 | nie |
| H5 powrót do średniej | CFD | 5 | +0.697 pkt % | 1.32 | nie |
| H5 powrót do średniej | kupno | 5 | +0.699 pkt % | 1.32 | nie |
| H5 powrót do średniej | opcja | 5 | +6.896 pkt % | 1.35 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **bez znaczenia**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | kupno: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 49292.1211 | -1.34% (-13 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49292.1211 | -1.47% (-15 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49292.1211 | +0.81% (+8 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1581.2 | -0.61% (-6 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1581.2 | -0.74% (-7 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1581.2 | +0.08% (+1 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.03 | -2.27% (-23 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.03 | -2.40% (-24 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.03 | +1.74% (+17 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8026 | -2.11% (-21 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8026 | -2.24% (-22 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8026 | +1.58% (+16 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 469.44 | +0.23% (+2 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 469.44 | +0.10% (+1 USD) |
| BNB-USD | CFD | spadek | 467.44 | 469.44 | -0.76% (-8 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0486 | -3.42% (-34 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0486 | -3.56% (-36 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0486 | +2.89% (+29 USD) |
- Suma długich w USD: -135

To nie jest porada inwestycyjna.