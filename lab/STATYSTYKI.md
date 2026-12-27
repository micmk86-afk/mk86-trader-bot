# Laboratorium na papierze: stan na 2026-12-27 01:27 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 97, na zysk: 34, na stratę: 63; pozycji, które były na minusie i zamknęły się na plusie: 34.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 9 | 0 / 9 | -8.087% | -13,48…-2,69% | -2.94 | <1% | 0 | -728 USD |
| H3 wybicie 20 świec | 17 | 6 / 11 | -1.932% | -3,90…+0,03% | -1.93 | 3% | 6 | -328 USD |
| H4 kup i sprzedaj naraz | 56 | 24 / 32 | -1.108% | -3,46…+1,25% | -0.92 | 18% | 24 | -621 USD |
| H5 powrót do średniej | 15 | 4 / 11 | -0.882% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 39 | 17 / 22 | -0.121% | -0,47…+0,23% | -0.68 | 25% | 17 | -47 USD |
| kupno | 19 | 2 / 17 | -1.202% | -1,65…-0,76% | -5.32 | <1% | 2 | -228 USD |
| opcja | 39 | 15 / 24 | -3.931% | -7,69…-0,17% | -2.05 | 2% | 15 | -1533 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 19 | 9 / 10 | -0.202% | -0,65…+0,24% | -0.9 | 18% | 2 | -38 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 97 | 34 / 63 | -1.865% | -3,41…-0,32% | -2.36 | <1% | 34 | -1809 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 20 | 10 / 10 | +0.058% | -0,47…+0,59% | 0.21 | 58% | 10 | +12 USD |
| CFD · wzrost | 19 | 7 / 12 | -0.310% | -0,75…+0,13% | -1.38 | 8% | 7 | -59 USD |
| kupno · wzrost | 19 | 2 / 17 | -1.202% | -1,65…-0,76% | -5.32 | <1% | 2 | -228 USD |
| opcja · spadek | 20 | 8 / 12 | -2.006% | -7,90…+3,89% | -0.67 | 25% | 8 | -401 USD |
| opcja · wzrost | 19 | 7 / 12 | -5.958% | -10,55…-1,37% | -2.54 | <1% | 7 | -1132 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 9 | 0 / 9 | -8.087% | -13,48…-2,69% | -2.94 | <1% | 0 | -728 USD |
| H3 wybicie 20 świec · krypto | 17 | 6 / 11 | -1.932% | -3,90…+0,03% | -1.93 | 3% | 6 | -328 USD |
| H4 kup i sprzedaj naraz · krypto | 56 | 24 / 32 | -1.108% | -3,46…+1,25% | -0.92 | 18% | 24 | -621 USD |
| H5 powrót do średniej · krypto | 15 | 4 / 11 | -0.882% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 47 | 17 / 30 | -2.078% | -4,42…+0,27% | -1.74 | 4% | 17 | -977 USD |
| trend spadkowy | 50 | 17 / 33 | -1.664% | -3,73…+0,40% | -1.58 | 6% | 17 | -832 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -8.301% | -14,80…-1,80% | -2.5 | <1% | 0 | -581 USD |
| H1 przecięcie średnich · trend spadkowy | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · panika | 6 | 3 / 3 | -0.548% | -1,91…+0,81% | -0.79 | 21% | 3 | -33 USD |
| H3 wybicie 20 świec · trend spadkowy | 11 | 3 / 8 | -2.686% | -5,59…+0,22% | -1.81 | 4% | 3 | -295 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 12 / 16 | -1.075% | -4,45…+2,30% | -0.62 | 27% | 12 | -301 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 28 | 12 / 16 | -1.141% | -4,48…+2,20% | -0.67 | 25% | 12 | -320 USD |
| H5 powrót do średniej · panika | 6 | 2 / 4 | -1.031% | -3,73…+1,67% | -0.75 | 23% | 2 | -62 USD |
| H5 powrót do średniej · trend spadkowy | 9 | 2 / 7 | -0.782% | -3,12…+1,56% | -0.66 | 25% | 2 | -70 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 8 | 0 / 8 | -5.974% | -10,27…-1,67% | -2.72 | <1% | 0 | -478 USD |
| koszty | 21 | 0 / 21 | -1.676% | -2,65…-0,70% | -3.38 | <1% | 0 | -352 USD |
| stop | 30 | 0 / 30 | -7.112% | -9,76…-4,46% | -5.27 | <1% | 0 | -2133 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 2 | +0.192 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 2 | +0.608 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 6 | +0.356 pkt % | 1.49 | nie |
| H3 wybicie 20 świec | opcja | 6 | +3.921 pkt % | 1.57 | nie |
| H4 kup i sprzedaj naraz | CFD | 11 | +0.597 pkt % | 1.22 | nie |
| H4 kup i sprzedaj naraz | kupno | 7 | +0.510 pkt % | 0.87 | nie |
| H4 kup i sprzedaj naraz | opcja | 11 | +7.356 pkt % | 1.4 | nie |
| H5 powrót do średniej | CFD | 1 | -0.214 pkt % | 0 | nie |
| H5 powrót do średniej | kupno | 1 | -0.213 pkt % | 0 | nie |
| H5 powrót do średniej | opcja | 1 | -2.781 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **bez znaczenia**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | kupno: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 49194.2812 | -1.54% (-15 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49194.2812 | -1.66% (-17 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49194.2812 | +1.01% (+10 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1575.77 | -0.95% (-9 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1575.77 | -1.07% (-11 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1575.77 | +0.42% (+4 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.68 | -2.84% (-28 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.68 | -2.97% (-30 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.68 | +2.32% (+23 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8003 | -2.39% (-24 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8003 | -2.51% (-25 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8003 | +1.86% (+19 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 466.06 | -0.50% (-5 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 466.06 | -0.62% (-6 USD) |
| BNB-USD | CFD | spadek | 467.44 | 466.06 | -0.03% (-0 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0486 | -3.46% (-35 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0486 | -3.59% (-36 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0486 | +2.94% (+29 USD) |
- Suma długich w USD: -156

To nie jest porada inwestycyjna.