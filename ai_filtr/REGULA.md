# AI odrzuca słabe sygnały ORB: meta-etykietowanie (pomysły 2.1, 2.2, 1.5; reguła zapisana 24.12.2026, przed liczeniem)

**Dane:** wszystkie transakcje ORB z backtestu na zapisanych świecach 5-minutowych (ulepszenie_orb/cechy.py, konfiguracja
bota: zakres 15 min, stop w połowie, cel 2R, koszt 0,02% na stronę), 51 sesji od 09.10 do 22.12.2026.
**Cechy (znane w chwili wejścia):** luka otwarcia, RVOL pierwszych 15 minut, szerokość zakresu, VIX z poprzedniego dnia,
godzina wybicia (minuty od otwarcia), dzień tygodnia, odległość stopu w % ceny.
**Model:** HistGradientBoostingClassifier (scikit-learn, ustawienia domyślne, random_state=0), uczy się, czy transakcja
skończy się zyskiem (R > 0). Bez strojenia parametrów.
**Podział w czasie (krok do przodu):** uczenie na pierwszych 30 sesjach, ocena na ostatnich 21 (model nie widział ich
wcześniej). Na sesjach oceny bot bierze tylko 30% transakcji z najwyższą przewidywaną szansą zysku (próg z sesji uczenia).
**Zaliczone, gdy:** średni wynik wybranych transakcji > 0 R i dolna granica przedziału 95% (losowanie całych dni) > 0,
oraz średni wynik wybranych > średni wynik wszystkich transakcji w sesjach oceny. Strategia „małpy” (losowe 30%
transakcji, 2000 losowań) jako punkt odniesienia (pomysł 2.7). Jedna próba. Zaliczone idzie najpierw na papier (60 sesji).
