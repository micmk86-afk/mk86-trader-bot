# Laboratorium na papierze: stan na 2026-12-26 03:05 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 6, na zysk: 0, na stratę: 6; pozycji, które były na minusie i zamknęły się na plusie: 0.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz | 6 | 0 / 6 | -6.011% | -1.99 | 2% | 0 | -361 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD | 2 | 0 / 2 | -1.300% | – | – | 0 | -26 USD |
| kupno | 2 | 0 / 2 | -1.198% | – | – | 0 | -24 USD |
| opcja | 2 | 0 / 2 | -15.535% | – | – | 0 | -311 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| krypto | 6 | 0 / 6 | -6.011% | -1.99 | 2% | 0 | -361 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD · wzrost | 2 | 0 / 2 | -1.300% | – | – | 0 | -26 USD |
| kupno · wzrost | 2 | 0 / 2 | -1.198% | – | – | 0 | -24 USD |
| opcja · wzrost | 2 | 0 / 2 | -15.535% | – | – | 0 | -311 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · krypto | 6 | 0 / 6 | -6.011% | -1.99 | 2% | 0 | -361 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| trend spadkowy | 6 | 0 / 6 | -6.011% | -1.99 | 2% | 0 | -361 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · trend spadkowy | 6 | 0 / 6 | -6.011% | -1.99 | 2% | 0 | -361 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| stop | 6 | 0 / 6 | -6.011% | -1.99 | 2% | 0 | -361 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H4 kup i sprzedaj naraz | CFD | 1 | +0.000 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | +0.000 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 1 | +0.000 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **bez znaczenia**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49502.1016 | -0.93% (-9 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49502.1016 | -1.03% (-10 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49502.1016 | +0.42% (+4 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1570.34 | -1.30% (-13 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1570.34 | -1.40% (-14 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1570.34 | +0.80% (+8 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.53 | -1.46% (-15 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.53 | -1.56% (-16 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.53 | +0.95% (+10 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8097 | -1.25% (-13 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8097 | -1.35% (-14 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8097 | +0.75% (+7 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 463.36 | -1.02% (-10 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 463.36 | -1.12% (-11 USD) |
| BNB-USD | CFD | spadek | 467.17 | 463.36 | +0.51% (+5 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0497 | -1.35% (-14 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0497 | -1.46% (-15 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0497 | +0.85% (+9 USD) |
- Suma długich w USD: -109

To nie jest porada inwestycyjna.