# Laboratorium na papierze: stan na 2026-12-26 10:15 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 38, na zysk: 14, na stratę: 24; pozycji, które były na minusie i zamknęły się na plusie: 14.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec | 12 | 6 / 6 | -0.571% | -2,04…+0,89% | -0.76 | 22% | 6 | -69 USD |
| H4 kup i sprzedaj naraz | 26 | 8 / 18 | -1.801% | -6,05…+2,44% | -0.83 | 20% | 8 | -468 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 16 | 8 / 8 | -0.025% | -0,68…+0,63% | -0.07 | 47% | 8 | -4 USD |
| kupno | 6 | 0 / 6 | -2.326% | -2,43…-2,22% | -44.32 | <1% | 0 | -140 USD |
| opcja | 16 | 6 / 10 | -2.458% | -9,45…+4,54% | -0.69 | 25% | 6 | -393 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 38 | 14 / 24 | -1.413% | -4,34…+1,51% | -0.95 | 17% | 14 | -537 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 10 | 8 / 2 | +0.817% | +0,23…+1,40% | 2.73 | >99% | 8 | +82 USD |
| CFD · wzrost | 6 | 0 / 6 | -1.428% | -1,53…-1,32% | -27.15 | <1% | 0 | -86 USD |
| kupno · wzrost | 6 | 0 / 6 | -2.326% | -2,43…-2,22% | -44.32 | <1% | 0 | -140 USD |
| opcja · spadek | 10 | 6 / 4 | +6.372% | -0,02…+12,77% | 1.95 | 97% | 6 | +637 USD |
| opcja · wzrost | 6 | 0 / 6 | -17.175% | -18,71…-15,64% | -21.92 | <1% | 0 | -1030 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · krypto | 12 | 6 / 6 | -0.571% | -2,04…+0,89% | -0.76 | 22% | 6 | -69 USD |
| H4 kup i sprzedaj naraz · krypto | 26 | 8 / 18 | -1.801% | -6,05…+2,44% | -0.83 | 20% | 8 | -468 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 7 | 3 / 4 | -0.333% | -7,68…+7,02% | -0.09 | 46% | 3 | -23 USD |
| trend spadkowy | 31 | 11 / 20 | -1.656% | -4,89…+1,58% | -1.0 | 16% | 11 | -513 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -1.000% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 10 | 5 / 5 | -0.486% | -2,23…+1,26% | -0.55 | 29% | 5 | -49 USD |
| H4 kup i sprzedaj naraz · panika | 5 | 2 / 3 | -0.066% | -10,68…+10,55% | -0.01 | 50% | 2 | -3 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 21 | 6 / 15 | -2.214% | -6,94…+2,51% | -0.92 | 18% | 6 | -465 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 2 | 0 / 2 | -3.706% | – | – | – | 0 | -74 USD |
| koszty | 4 | 0 / 4 | -1.392% | -2,82…+0,03% | -1.91 | 3% | 0 | -56 USD |
| stop | 18 | 0 / 18 | -6.976% | -10,44…-3,51% | -3.94 | <1% | 0 | -1256 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H3 wybicie 20 świec | CFD | 3 | -1.135 pkt % | -2.0 | nie |
| H3 wybicie 20 świec | opcja | 3 | -12.536 pkt % | -1.99 | nie |
| H4 kup i sprzedaj naraz | CFD | 2 | +0.005 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -0.013 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 2 | -0.347 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 48795.6094 | -2.34% (-23 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48795.6094 | -2.44% (-24 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48795.6094 | +1.83% (+18 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1558.22 | -2.05% (-21 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1558.22 | -2.16% (-22 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1558.22 | +1.54% (+15 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.7 | -2.81% (-28 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.7 | -2.92% (-29 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.7 | +2.30% (+23 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7996 | -2.47% (-25 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7996 | -2.58% (-26 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7996 | +1.96% (+20 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 462.66 | -1.22% (-12 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 462.66 | -1.33% (-13 USD) |
| BNB-USD | CFD | spadek | 467.44 | 462.66 | +0.71% (+7 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0489 | -2.83% (-28 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0489 | -2.94% (-29 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0489 | +2.32% (+23 USD) |
- Suma długich w USD: -174

To nie jest porada inwestycyjna.