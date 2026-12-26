# Laboratorium na papierze: stan na 2026-12-26 06:54 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 26, na zysk: 8, na stratę: 18; pozycji, które były na minusie i zamknęły się na plusie: 8.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz | 26 | 8 / 18 | -1.572% | -0.72 | 24% | 8 | -409 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD | 10 | 4 / 6 | -0.114% | -0.21 | 42% | 4 | -11 USD |
| kupno | 6 | 0 / 6 | -1.326% | -25.26 | <1% | 0 | -80 USD |
| opcja | 10 | 4 / 6 | -3.177% | -0.55 | 29% | 4 | -318 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| krypto | 26 | 8 / 18 | -1.572% | -0.72 | 24% | 8 | -409 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD · spadek | 4 | 4 / 0 | +1.856% | 13.6 | >99% | 4 | +74 USD |
| CFD · wzrost | 6 | 0 / 6 | -1.428% | -27.15 | <1% | 0 | -86 USD |
| kupno · wzrost | 6 | 0 / 6 | -1.326% | -25.26 | <1% | 0 | -80 USD |
| opcja · spadek | 4 | 4 / 0 | +17.867% | 16.31 | >99% | 4 | +715 USD |
| opcja · wzrost | 6 | 0 / 6 | -17.207% | -21.75 | <1% | 0 | -1032 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · krypto | 26 | 8 / 18 | -1.572% | -0.72 | 24% | 8 | -409 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| panika | 13 | 4 / 9 | -1.471% | -0.46 | 32% | 4 | -191 USD |
| trend spadkowy | 13 | 4 / 9 | -1.673% | -0.55 | 29% | 4 | -217 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · panika | 13 | 4 / 9 | -1.471% | -0.46 | 32% | 4 | -191 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 13 | 4 / 9 | -1.673% | -0.55 | 29% | 4 | -217 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| stop | 18 | 0 / 18 | -6.654% | -3.64 | <1% | 0 | -1198 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H4 kup i sprzedaj naraz | CFD | 3 | +0.018 pkt % | 1.0 | nie |
| H4 kup i sprzedaj naraz | kupno | 2 | +0.027 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 3 | +0.195 pkt % | 1.0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 48965.8789 | -1.99% (-20 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48965.8789 | -2.10% (-21 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48965.8789 | +1.49% (+15 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1559.67 | -1.96% (-20 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1559.67 | -2.07% (-21 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1559.67 | +1.46% (+15 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.87 | -2.53% (-25 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.87 | -2.64% (-26 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.87 | +2.03% (+20 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8023 | -2.14% (-21 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8023 | -2.25% (-22 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8023 | +1.64% (+16 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 462.41 | -1.28% (-13 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 462.41 | -1.38% (-14 USD) |
| BNB-USD | CFD | spadek | 467.44 | 462.41 | +0.77% (+8 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0493 | -2.17% (-22 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0493 | -2.28% (-23 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0493 | +1.66% (+17 USD) |
- Suma długich w USD: -157

To nie jest porada inwestycyjna.