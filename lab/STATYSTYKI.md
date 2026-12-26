# Laboratorium na papierze: stan na 2026-12-26 20:03 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 91, na zysk: 34, na stratę: 57; pozycji, które były na minusie i zamknęły się na plusie: 34.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 6 | 0 / 6 | -9.395% | -16,75…-2,04% | -2.5 | <1% | 0 | -564 USD |
| H3 wybicie 20 świec | 14 | 6 / 8 | -1.294% | -3,17…+0,58% | -1.35 | 9% | 6 | -181 USD |
| H4 kup i sprzedaj naraz | 56 | 24 / 32 | -1.108% | -3,46…+1,25% | -0.92 | 18% | 24 | -621 USD |
| H5 powrót do średniej | 15 | 4 / 11 | -0.881% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 37 | 17 / 20 | -0.073% | -0,43…+0,29% | -0.4 | 34% | 17 | -27 USD |
| kupno | 17 | 2 / 15 | -1.118% | -1,60…-0,64% | -4.57 | <1% | 2 | -190 USD |
| opcja | 37 | 15 / 22 | -3.461% | -7,37…+0,45% | -1.74 | 4% | 15 | -1281 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 17 | 9 / 8 | -0.118% | -0,60…+0,36% | -0.48 | 32% | 2 | -20 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 91 | 34 / 57 | -1.646% | -3,26…-0,03% | -1.99 | 2% | 34 | -1498 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 20 | 10 / 10 | +0.058% | -0,47…+0,59% | 0.21 | 58% | 10 | +12 USD |
| CFD · wzrost | 17 | 7 / 10 | -0.226% | -0,70…+0,25% | -0.93 | 18% | 7 | -38 USD |
| kupno · wzrost | 17 | 2 / 15 | -1.118% | -1,60…-0,64% | -4.57 | <1% | 2 | -190 USD |
| opcja · spadek | 20 | 8 / 12 | -2.008% | -7,90…+3,88% | -0.67 | 25% | 8 | -402 USD |
| opcja · wzrost | 17 | 7 / 10 | -5.171% | -10,18…-0,17% | -2.02 | 2% | 7 | -879 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 6 | 0 / 6 | -9.395% | -16,75…-2,04% | -2.5 | <1% | 0 | -564 USD |
| H3 wybicie 20 świec · krypto | 14 | 6 / 8 | -1.294% | -3,17…+0,58% | -1.35 | 9% | 6 | -181 USD |
| H4 kup i sprzedaj naraz · krypto | 56 | 24 / 32 | -1.108% | -3,46…+1,25% | -0.92 | 18% | 24 | -621 USD |
| H5 powrót do średniej · krypto | 15 | 4 / 11 | -0.881% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 17 | 8 / 9 | -1.874% | -6,20…+2,45% | -0.85 | 20% | 8 | -319 USD |
| trend spadkowy | 74 | 26 / 48 | -1.593% | -3,33…+0,15% | -1.8 | 4% | 26 | -1179 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 2 | 0 / 2 | -11.340% | – | – | – | 0 | -227 USD |
| H1 przecięcie średnich · trend spadkowy | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.997% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 12 | 5 / 7 | -1.343% | -3,52…+0,84% | -1.21 | 11% | 5 | -161 USD |
| H4 kup i sprzedaj naraz · panika | 10 | 5 / 5 | -0.990% | -7,25…+5,26% | -0.31 | 38% | 5 | -99 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 46 | 19 / 27 | -1.134% | -3,69…+1,42% | -0.87 | 19% | 19 | -522 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.904% | -0,73…+2,54% | 1.09 | 86% | 2 | +27 USD |
| H5 powrót do średniej · trend spadkowy | 12 | 2 / 10 | -1.327% | -3,37…+0,72% | -1.27 | 10% | 2 | -159 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 8 | 0 / 8 | -5.973% | -10,27…-1,67% | -2.72 | <1% | 0 | -478 USD |
| koszty | 21 | 0 / 21 | -1.676% | -2,65…-0,70% | -3.38 | <1% | 0 | -352 USD |
| stop | 24 | 0 / 24 | -7.591% | -10,70…-4,48% | -4.78 | <1% | 0 | -1822 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 2 | +0.192 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 2 | +0.609 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 6 | +0.278 pkt % | 1.14 | nie |
| H3 wybicie 20 świec | opcja | 6 | +3.031 pkt % | 1.19 | nie |
| H4 kup i sprzedaj naraz | CFD | 8 | +0.772 pkt % | 1.37 | nie |
| H4 kup i sprzedaj naraz | kupno | 4 | +0.794 pkt % | 1.13 | nie |
| H4 kup i sprzedaj naraz | opcja | 8 | +9.168 pkt % | 1.53 | nie |
| H5 powrót do średniej | CFD | 3 | +0.631 pkt % | 0.98 | nie |
| H5 powrót do średniej | kupno | 3 | +0.631 pkt % | 0.97 | nie |
| H5 powrót do średniej | opcja | 3 | +6.301 pkt % | 1.09 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49463.2305 | -1.00% (-10 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49463.2305 | -1.12% (-11 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49463.2305 | +0.48% (+5 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1579.5 | -0.71% (-7 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1579.5 | -0.83% (-8 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1579.5 | +0.19% (+2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.26 | -1.90% (-19 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.26 | -2.02% (-20 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.26 | +1.38% (+14 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8068 | -1.59% (-16 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8068 | -1.71% (-17 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8068 | +1.07% (+11 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 467.08 | -0.28% (-3 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 467.08 | -0.40% (-4 USD) |
| BNB-USD | CFD | spadek | 467.44 | 467.08 | -0.24% (-2 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0492 | -2.33% (-23 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0492 | -2.45% (-24 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0492 | +1.81% (+18 USD) |
- Suma długich w USD: -116

To nie jest porada inwestycyjna.