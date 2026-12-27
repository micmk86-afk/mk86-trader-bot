# Laboratorium na papierze: stan na 2026-12-27 05:08 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 105, na zysk: 36, na stratę: 69; pozycji, które były na minusie i zamknęły się na plusie: 36.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 11 | 0 / 11 | -7.590% | -12,21…-2,97% | -3.22 | <1% | 0 | -835 USD |
| H3 wybicie 20 świec | 18 | 8 / 10 | -1.679% | -3,84…+0,48% | -1.52 | 6% | 8 | -302 USD |
| H4 kup i sprzedaj naraz | 58 | 24 / 34 | -1.236% | -3,52…+1,05% | -1.06 | 14% | 24 | -717 USD |
| H5 powrót do średniej | 18 | 4 / 14 | -1.713% | -3,74…+0,31% | -1.66 | 5% | 4 | -308 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 43 | 18 / 25 | -0.145% | -0,47…+0,18% | -0.88 | 19% | 18 | -63 USD |
| kupno | 19 | 2 / 17 | -1.217% | -1,67…-0,77% | -5.34 | <1% | 2 | -231 USD |
| opcja | 43 | 16 / 27 | -4.345% | -7,83…-0,85% | -2.44 | <1% | 16 | -1868 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 19 | 9 / 10 | -0.217% | -0,67…+0,23% | -0.95 | 17% | 2 | -41 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 105 | 36 / 69 | -2.059% | -3,54…-0,58% | -2.74 | <1% | 36 | -2162 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 24 | 11 / 13 | -0.003% | -0,46…+0,46% | -0.01 | 50% | 11 | -1 USD |
| CFD · wzrost | 19 | 7 / 12 | -0.325% | -0,77…+0,12% | -1.43 | 8% | 7 | -62 USD |
| kupno · wzrost | 19 | 2 / 17 | -1.217% | -1,67…-0,77% | -5.34 | <1% | 2 | -231 USD |
| opcja · spadek | 24 | 9 / 15 | -2.950% | -8,03…+2,13% | -1.14 | 13% | 9 | -708 USD |
| opcja · wzrost | 19 | 7 / 12 | -6.107% | -10,74…-1,48% | -2.59 | <1% | 7 | -1160 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 11 | 0 / 11 | -7.590% | -12,21…-2,97% | -3.22 | <1% | 0 | -835 USD |
| H3 wybicie 20 świec · krypto | 18 | 8 / 10 | -1.679% | -3,84…+0,48% | -1.52 | 6% | 8 | -302 USD |
| H4 kup i sprzedaj naraz · krypto | 58 | 24 / 34 | -1.236% | -3,52…+1,05% | -1.06 | 14% | 24 | -717 USD |
| H5 powrót do średniej · krypto | 18 | 4 / 14 | -1.713% | -3,74…+0,31% | -1.66 | 5% | 4 | -308 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 52 | 19 / 33 | -2.156% | -4,34…+0,03% | -1.94 | 3% | 19 | -1121 USD |
| trend spadkowy | 53 | 17 / 36 | -1.965% | -3,98…+0,04% | -1.92 | 3% | 17 | -1041 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -8.313% | -14,82…-1,80% | -2.5 | <1% | 0 | -582 USD |
| H1 przecięcie średnich · trend spadkowy | 4 | 0 / 4 | -6.325% | -12,96…+0,31% | -1.87 | 3% | 0 | -253 USD |
| H3 wybicie 20 świec · panika | 8 | 5 / 3 | +0.037% | -1,41…+1,48% | 0.05 | 52% | 5 | +3 USD |
| H3 wybicie 20 świec · trend spadkowy | 10 | 3 / 7 | -3.051% | -6,62…+0,52% | -1.67 | 5% | 3 | -305 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 12 / 16 | -1.085% | -4,47…+2,30% | -0.63 | 26% | 12 | -304 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 30 | 12 / 18 | -1.376% | -4,53…+1,77% | -0.86 | 19% | 12 | -413 USD |
| H5 powrót do średniej · panika | 9 | 2 / 7 | -2.645% | -5,99…+0,69% | -1.55 | 6% | 2 | -238 USD |
| H5 powrót do średniej · trend spadkowy | 9 | 2 / 7 | -0.782% | -3,12…+1,56% | -0.66 | 25% | 2 | -70 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 10 | 0 / 10 | -5.676% | -9,28…-2,07% | -3.09 | <1% | 0 | -568 USD |
| koszty | 23 | 0 / 23 | -2.011% | -3,18…-0,84% | -3.37 | <1% | 0 | -462 USD |
| stop | 32 | 0 / 32 | -7.251% | -9,82…-4,68% | -5.53 | <1% | 0 | -2320 USD |
| sygnał | 4 | 0 / 4 | -8.475% | -17,01…+0,06% | -1.95 | 3% | 0 | -339 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 3 | -0.546 pkt % | -0.76 | nie |
| H1 przecięcie średnich | opcja | 3 | -5.074 pkt % | -0.93 | nie |
| H3 wybicie 20 świec | CFD | 7 | +0.415 pkt % | 1.95 | nie |
| H3 wybicie 20 świec | opcja | 7 | +4.432 pkt % | 2.02 | tak |
| H4 kup i sprzedaj naraz | CFD | 17 | +0.409 pkt % | 1.18 | nie |
| H4 kup i sprzedaj naraz | kupno | 10 | +0.263 pkt % | 0.58 | nie |
| H4 kup i sprzedaj naraz | opcja | 17 | +5.287 pkt % | 1.42 | nie |
| H5 powrót do średniej | CFD | 4 | +0.381 pkt % | 0.7 | nie |
| H5 powrót do średniej | kupno | 4 | +0.383 pkt % | 0.7 | nie |
| H5 powrót do średniej | opcja | 4 | +3.357 pkt % | 0.72 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **bez znaczenia**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49159.6602 | -1.61% (-16 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49159.6602 | -1.74% (-17 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49159.6602 | +1.08% (+11 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1576.48 | -0.91% (-9 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1576.48 | -1.04% (-10 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1576.48 | +0.39% (+4 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.87 | -2.53% (-25 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.87 | -2.66% (-27 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.87 | +2.00% (+20 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8016 | -2.24% (-22 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8016 | -2.37% (-24 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8016 | +1.71% (+17 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 467.08 | -0.22% (-2 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 467.08 | -0.35% (-3 USD) |
| BNB-USD | CFD | spadek | 467.17 | 467.08 | -0.31% (-3 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0484 | -3.86% (-39 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0484 | -3.99% (-40 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0484 | +3.33% (+33 USD) |
- Suma długich w USD: -153

To nie jest porada inwestycyjna.