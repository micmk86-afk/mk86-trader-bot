# Sprawdzenie reguł z filmów o wykresach (reguła zapisana 25.12.2026, przed liczeniem)
Dane: dzienne świece (otwarcie, maksimum, minimum, zamknięcie, wolumen) z Yahoo, 2005–2025, dla 33 dużych spółek
i ETF-ów z USA oraz 15 dużych spółek z GPW (lista w test.py). Wejście na zamknięciu dnia sygnału.
Miara: zwrot w okresie trzymania minus średni zwrot tej samej spółki w takim samym okresie (wszystkie dni), po koszcie 0,2%.
Sześć reguł (Bonferroni na 6: przedział 1−0,05/6, bootstrap po miesiącach):
1. **Młotek po spadku:** 5 dni wcześniej −3% lub gorzej; dolny knot ≥ 2 × korpus; górny knot ≤ korpus. Trzymanie 5 dni.
2. **Objęcie wzrostowe po spadku:** 5 dni −3% lub gorzej; wczoraj czerwona, dziś zielona, korpus dziś obejmuje wczorajszy. 5 dni.
3. **Doji tygodniowe po spadku:** świeca tygodniowa z korpusem ≤ 10% zakresu, 4 tygodnie wcześniej −5% lub gorzej. 4 tygodnie (20 sesji).
4. **Wybicie z wolumenem:** zamknięcie powyżej maksimum 50 sesji i wolumen ≥ 2 × średnia 50 sesji. 10 dni.
5. **Odbicie od wsparcia dotkniętego 3 razy:** poziom = minimum z sesji t−120…t−20; co najmniej 2 wcześniejsze dotknięcia
   (minimum w odległości 1,5%, odstęp ≥ 5 sesji) i dziś trzecie, z zamknięciem nad poziomem. 10 dni.
6. **Trend z rosnących szczytów i dołków:** dwa ostatnie szczyty i dwa ostatnie dołki (punkty zwrotne ±10 sesji) rosną. 20 dni.
**Zaliczona**, gdy średnia > 0, dolna granica > 0 i średnia > 0 osobno w 2005–2014 i 2015–2025.
