# Laboratorium na papierze: stan na 2026-12-26 20:38 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 91, na zysk: 34, na stratę: 57; pozycji, które były na minusie i zamknęły się na plusie: 34.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 6 | 0 / 6 | -9.409% | -16,77…-2,04% | -2.5 | <1% | 0 | -565 USD |
| H3 wybicie 20 świec | 14 | 6 / 8 | -1.308% | -3,20…+0,58% | -1.36 | 9% | 6 | -183 USD |
| H4 kup i sprzedaj naraz | 56 | 24 / 32 | -1.117% | -3,47…+1,24% | -0.93 | 18% | 24 | -625 USD |
| H5 powrót do średniej | 15 | 4 / 11 | -0.886% | -2,59…+0,82% | -1.02 | 15% | 4 | -133 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 37 | 17 / 20 | -0.074% | -0,43…+0,29% | -0.4 | 34% | 17 | -27 USD |
| kupno | 17 | 2 / 15 | -1.119% | -1,60…-0,64% | -4.58 | <1% | 2 | -190 USD |
| opcja | 37 | 15 / 22 | -3.482% | -7,39…+0,43% | -1.75 | 4% | 15 | -1288 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 17 | 9 / 8 | -0.119% | -0,60…+0,36% | -0.49 | 31% | 2 | -20 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 91 | 34 / 57 | -1.655% | -3,27…-0,04% | -2.0 | 2% | 34 | -1506 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 20 | 10 / 10 | +0.057% | -0,47…+0,59% | 0.21 | 58% | 10 | +12 USD |
| CFD · wzrost | 17 | 7 / 10 | -0.228% | -0,70…+0,25% | -0.94 | 17% | 7 | -39 USD |
| kupno · wzrost | 17 | 2 / 15 | -1.119% | -1,60…-0,64% | -4.58 | <1% | 2 | -190 USD |
| opcja · spadek | 20 | 8 / 12 | -2.019% | -7,91…+3,87% | -0.67 | 25% | 8 | -404 USD |
| opcja · wzrost | 17 | 7 / 10 | -5.204% | -10,21…-0,20% | -2.04 | 2% | 7 | -885 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 6 | 0 / 6 | -9.409% | -16,77…-2,04% | -2.5 | <1% | 0 | -565 USD |
| H3 wybicie 20 świec · krypto | 14 | 6 / 8 | -1.308% | -3,20…+0,58% | -1.36 | 9% | 6 | -183 USD |
| H4 kup i sprzedaj naraz · krypto | 56 | 24 / 32 | -1.117% | -3,47…+1,24% | -0.93 | 18% | 24 | -625 USD |
| H5 powrót do średniej · krypto | 15 | 4 / 11 | -0.886% | -2,59…+0,82% | -1.02 | 15% | 4 | -133 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 17 | 8 / 9 | -1.870% | -6,17…+2,43% | -0.85 | 20% | 8 | -318 USD |
| trend spadkowy | 74 | 26 / 48 | -1.605% | -3,35…+0,14% | -1.81 | 4% | 26 | -1188 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 2 | 0 / 2 | -11.277% | – | – | – | 0 | -226 USD |
| H1 przecięcie średnich · trend spadkowy | 4 | 0 / 4 | -8.474% | -17,01…+0,06% | -1.95 | 3% | 0 | -339 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 12 | 5 / 7 | -1.362% | -3,56…+0,84% | -1.21 | 11% | 5 | -163 USD |
| H4 kup i sprzedaj naraz · panika | 10 | 5 / 5 | -0.992% | -7,21…+5,23% | -0.31 | 38% | 5 | -99 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 46 | 19 / 27 | -1.144% | -3,70…+1,42% | -0.88 | 19% | 19 | -526 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.882% | -0,72…+2,48% | 1.08 | 86% | 2 | +26 USD |
| H5 powrót do średniej · trend spadkowy | 12 | 2 / 10 | -1.327% | -3,37…+0,72% | -1.27 | 10% | 2 | -159 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 8 | 0 / 8 | -5.951% | -10,22…-1,68% | -2.73 | <1% | 0 | -476 USD |
| koszty | 21 | 0 / 21 | -1.696% | -2,67…-0,72% | -3.4 | <1% | 0 | -356 USD |
| stop | 24 | 0 / 24 | -7.590% | -10,70…-4,48% | -4.78 | <1% | 0 | -1821 USD |
| sygnał | 4 | 0 / 4 | -8.474% | -17,01…+0,06% | -1.95 | 3% | 0 | -339 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 2 | +0.172 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 2 | +0.397 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 6 | +0.279 pkt % | 1.13 | nie |
| H3 wybicie 20 świec | opcja | 6 | +3.046 pkt % | 1.18 | nie |
| H4 kup i sprzedaj naraz | CFD | 8 | +0.772 pkt % | 1.37 | nie |
| H4 kup i sprzedaj naraz | kupno | 4 | +0.792 pkt % | 1.12 | nie |
| H4 kup i sprzedaj naraz | opcja | 8 | +9.161 pkt % | 1.53 | nie |
| H5 powrót do średniej | CFD | 3 | +0.627 pkt % | 0.98 | nie |
| H5 powrót do średniej | kupno | 3 | +0.628 pkt % | 0.97 | nie |
| H5 powrót do średniej | opcja | 3 | +6.263 pkt % | 1.09 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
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
| BTC-USD | kupno | wzrost | 49864.1797 | 49463.2305 | -1.00% (-10 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49463.2305 | -1.12% (-11 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49463.2305 | +0.48% (+5 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1579.7 | -0.71% (-7 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1579.7 | -0.83% (-8 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1579.7 | +0.19% (+2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.26 | -1.90% (-19 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.26 | -2.02% (-20 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.26 | +1.38% (+14 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8068 | -1.61% (-16 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8068 | -1.73% (-17 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8068 | +1.09% (+11 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 467.08 | -0.22% (-2 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 467.08 | -0.34% (-3 USD) |
| BNB-USD | CFD | spadek | 467.17 | 467.08 | -0.30% (-3 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0492 | -2.33% (-23 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0492 | -2.45% (-24 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0492 | +1.81% (+18 USD) |
- Suma długich w USD: -116

To nie jest porada inwestycyjna.