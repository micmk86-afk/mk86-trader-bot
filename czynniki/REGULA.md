# Trzy zjawiska z badań: momentum, niska zmienność, dryf po wynikach (reguła zapisana 24.12.2026, przed liczeniem)

Parametry wzięte z literatury, bez strojenia. Każdy wariant liczony raz.

**Spółki:** skład S&P 500 z dnia każdej decyzji (przezywalnosc/sklad.csv, bez błędu przeżywalności); ceny Yahoo
10 lat, dziennie, z dywidendami. Spółek wycofanych Yahoo nie ma: liczymy, ilu brakuje (wynik trochę zawyżony).
**Okres oceny:** decyzje od 2017-01 do 2026-11. **Koszt:** 0,1% za każdą stronę transakcji.

**F1 Momentum 12–1** (Jegadeesh i Titman 1993): na koniec każdego miesiąca ranking spółek po zwrocie od 12 do
1 miesiąca wstecz (bez ostatniego miesiąca); kup równo 10% najlepszych, trzymaj miesiąc. Porównanie: równy udział
we wszystkich spółkach z danymi w tym miesiącu. Koszt liczony od faktycznej wymiany składu.
**F2 Niska zmienność** (Blitz i van Vliet 2007): ranking po odchyleniu dziennych zwrotów z ostatnich 252 sesji;
kup 10% najspokojniejszych, trzymaj miesiąc, to samo porównanie i koszty. Dodatkowo opis: najgorszy spadek.
**F3 Dryf po wynikach (PEAD)** (Bernard i Thomas 1989): z raportów 10-Q w SEC (data.sec.gov, zysk na akcję
rozwodniony, kwartał 3-miesięczny) niespodzianka SUE = (EPS − EPS sprzed roku) / odchylenie 8 poprzednich takich
różnic. Kup, gdy SUE w górnych 10% wszystkich niespodzianek danego kwartału kalendarzowego, na otwarciu sesji po dacie
złożenia raportu; trzymaj 60 sesji; wynik minus SPY w tym samym czasie, koszt 0,2% za całość.

**Zaliczone, gdy:** średni miesięczny wynik ponad porównanie > 0 i przedział 95% z losowania miesięcy cały powyżej
zera, oraz osobno w drugiej połowie (2022-01 – 2026-11) średnia > 0. Wynik nie zmienia IKE (podział 25/35/40
zostaje); zaliczone zjawisko trafia tylko do testu na papierze i na drugi rynek (GPW).
