# Nauka przewidywania rynków (26.12.2026, reguła: REGULA.md) – ❌ 0 z 30. To nie jest porada inwestycyjna.
Model uczy się tylko na latach przed prognozowanym rokiem (uczenie krokowe), 10 rynków × 3 horyzonty, ok. 110 tys. prognoz poza próbą.
| rynek | 1 dzień: trafność / „zawsze w górę” | 5 dni | 21 dni | strategia (p > 0,55) vs trzymanie, 21 dni |
|---|---|---|---|---|
| S&P 500 (od 1999) | 53,4% / 54,3% | 57,6% / 57,8% | 62,6% / 64,2% | 5,6% vs 8,4% rocznie |
| Nasdaq 100 | 54,1% / 55,3% | 57,9% / 59,1% | 63,5% / 65,1% | 9,9% vs 14,4% |
| akcje świata | 52,8% / 54,2% | 57,7% / 59,5% | 63,9% / 65,3% | 4,6% vs 9,7% |
| DAX | 53,1% / 53,5% | 55,4% / 56,7% | 58,1% / 60,3% | 1,7% vs 8,1% |
| WIG20 (ETF, mało danych) | 54,8% / 55,2% | 51,4% / 62,4% | 60,5% / 75,2% | 26% vs 45% |
| bitcoin | 50,9% / 50,5% | 52,6% / 52,7% | 53,2% / 52,9% | 27% vs 30% |
| ethereum | 52,0% / 50,9% | 51,1% / 49,9% | 47,9% / 47,2% | −26% vs 6% |
| złoto | 52,1% / 52,8% | 53,8% / 54,2% | 52,7% / 53,9% | 1,4% vs 6,9% |
| euro w złotych | **52,1% / 48,6%** (z = 2,7) | 51,5% / 48,8% | 50,7% / 48,4% | – |
| dolar w złotych | 49,9% / 49,4% | 50,8% / 49,4% | 50,1% / 50,0% | – |
**Najbliżej przewagi:** euro w złotych na 1 dzień (52% trafności, przewaga w obu połowach), ale poniżej progu (z = 2,7 < 3,1), z gorszym wynikiem Briera,
a handel tym sygnałem po kosztach dawał −1,8% rocznie. Na akcjach model trafia rzadziej niż proste „zawsze w górę” – bo rynki akcji częściej rosną.
**Wniosek:** na danych cenowych (trendy, średnie, RSI, zmienność, VIX) kierunku nie da się przewidzieć lepiej niż „rynek zwykle rośnie”.
Laboratorium od dziś robi takie prognozy codziennie na żywo i ocenia je automatycznie (lab/PROGNOZY.md) – jeśli coś zacznie działać, będzie to widać.
