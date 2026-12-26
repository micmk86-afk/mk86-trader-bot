# Laboratorium na papierze: stan na 2026-12-26 03:48 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 9, na zysk: 0, na stratę: 9; pozycji, które były na minusie i zamknęły się na plusie: 0.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz | 9 | 0 / 9 | -6.411% | -2.49 | <1% | 0 | -577 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD | 3 | 0 / 3 | -1.363% | -15.77 | <1% | 0 | -41 USD |
| kupno | 3 | 0 / 3 | -1.261% | -14.59 | <1% | 0 | -38 USD |
| opcja | 3 | 0 / 3 | -16.608% | -13.71 | <1% | 0 | -498 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| krypto | 9 | 0 / 9 | -6.411% | -2.49 | <1% | 0 | -577 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD · wzrost | 3 | 0 / 3 | -1.363% | -15.77 | <1% | 0 | -41 USD |
| kupno · wzrost | 3 | 0 / 3 | -1.261% | -14.59 | <1% | 0 | -38 USD |
| opcja · wzrost | 3 | 0 / 3 | -16.608% | -13.71 | <1% | 0 | -498 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · krypto | 9 | 0 / 9 | -6.411% | -2.49 | <1% | 0 | -577 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| panika | 3 | 0 / 3 | -7.209% | -1.25 | 11% | 0 | -216 USD |
| trend spadkowy | 6 | 0 / 6 | -6.012% | -1.99 | 2% | 0 | -361 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · panika | 3 | 0 / 3 | -7.209% | -1.25 | 11% | 0 | -216 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 6 | 0 / 6 | -6.012% | -1.99 | 2% | 0 | -361 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| stop | 9 | 0 / 9 | -6.411% | -2.49 | <1% | 0 | -577 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H4 kup i sprzedaj naraz | CFD | 2 | -0.023 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 2 | -0.022 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 2 | -0.407 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H4 kup i sprzedaj naraz | CFD: **zaszkodził**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 49502.8281 | -0.92% (-9 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49502.8281 | -1.02% (-10 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49502.8281 | +0.41% (+4 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1570.34 | -1.29% (-13 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1570.34 | -1.39% (-14 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1570.34 | +0.79% (+8 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.53 | -1.46% (-15 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.53 | -1.56% (-16 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.53 | +0.95% (+10 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8097 | -1.24% (-12 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8097 | -1.34% (-13 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8097 | +0.74% (+7 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 463.36 | -1.07% (-11 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 463.36 | -1.17% (-12 USD) |
| BNB-USD | CFD | spadek | 467.44 | 463.36 | +0.57% (+6 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0497 | -1.35% (-14 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0497 | -1.46% (-15 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0497 | +0.85% (+9 USD) |
- Suma długich w USD: -110

To nie jest porada inwestycyjna.