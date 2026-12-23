# Niespodzianki w spółkach z GPW: czy kurs „ciągnie dalej” po dużym skoku? (zapisane 24.12.2026, przed liczeniem)

Dla GPW nie ma darmowych dat raportów ani prognoz analityków, więc niespodziankę mierzymy reakcją kursu.

**Zdarzenie**: dzień, w którym spółka zyskała (lub straciła) co najmniej 5 punktów procentowych więcej niż średnia
wszystkich spółek z listy tego dnia. Kolejne zdarzenie tej samej spółki liczy się dopiero po 20 sesjach.

**Lista**: 30 dużych spółek z GPW (spis w test.py), dzienne kursy z dywidendami z Yahoo, cała dostępna historia.

**Wynik**: kupno na zamknięciu dnia **po** zdarzeniu (dzień zwłoki, bo raporty często wychodzą po sesji),
trzymanie 20 sesji, wynik minus średnia listy w tym samym czasie, minus 0,4% kosztów (spread i poślizg).

**Zaliczone** (osobno dla skoków w górę i w dół), gdy w latach od 2016 średni wynik po kosztach ma właściwy znak
(w górę: dodatni = „kupuj po dobrej wiadomości”; w dół: ujemny = „sprzedaj / omijaj po złej wiadomości”), a 95%
przedział z losowania całych miesięcy nie obejmuje zera. Lata do 2015 pokazujemy tylko dla porównania.

Wynik nie zmienia bota ORB ani planu IKE.
