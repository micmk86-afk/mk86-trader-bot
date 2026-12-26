# Testy pomysłów ze 102 filmów YouTube (26.12.2026, reguła: REGULA.md) – ❌ 0 z 6 po kontroli. To nie jest porada inwestycyjna.
Ocena tylko na latach 2018–2026, których wybór ustawień nie widział; porównanie z „losowym bliźniakiem” (200 losowych wersji z tą samą liczbą i długością transakcji).
| test | wynik | werdykt |
|---|---|---|
| F1 odwrót do średniej, RSI(5) < 20, 30 rynków | bije bliźniaka na **20/30** rynków (dokładnie jak w filmie), mediana Sharpe'a 0,58, ale p = 0,049 > 0,0083 | ❌ najbliżej, nie do odróżnienia od szczęścia |
| F2 wybicie z kanału 100 sesji | bije bliźniaka na 7/30 | ❌ |
| F3 „trzy części” Groka (SMA 50/150/200) | formalnie ✅ na QQQ i SPY; **kontrola po fakcie: na 7 z 8 innych rynków gorszy w drugiej połowie, a zwykły stały udział ~70% akcji daje to samo lub lepiej** | ❌ efekt tylko Nasdaqa |
| F4 IBS (kupno przy zamknięciu w dolnych 10% dnia) | bije bliźniaka na 4/4, ale t = 0,3–2,2 (próg 2,64); średnio 0,02–0,22% na transakcję | ❌ słabe, zjawisko osłabło po 2012 |
| F5 wyłącznik „zanik przewagi” | poprawia 10/30 (F1), 9/30 (F2) | ❌ szkodzi |
| F6 przerwa po 3 stratach z rzędu | poprawia **1/30** (F1), 0/30 (F2) | ❌ wyraźnie szkodzi: po serii strat zwykle przychodzi odbicie |

**Wnioski:**
- Odwrót do średniej (kupno po kilkudniowym spadku) jest najlepszy z całej rodziny pomysłów, tak jak mówią filmy – ale przewaga jest za mała, żeby ją odróżnić od szczęścia.
- Mniejszy spadek strategii z trzema średnimi to głównie skutek trzymania mniejszej części pieniędzy w akcjach, a nie trafiania w krachy.
- Przerwa po 3 stratach pomaga człowiekowi (chroni przed zemstą na rynku), ale mechanicznej strategii odbiera najlepsze wejścia. Zostaje w bocie tylko jako zasada dyscypliny dla Ciebie (/dyscyplina), nie dla sygnałów.
Pliki: test.py, wynik.json, kontrola_f3.py, kontrola_f3.json.
