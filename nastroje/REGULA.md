# Nastroje ze StockTwits a ruch kursu: czy w szumie komentarzy jest wzór? (zapisane 24.12.2026, przed zebraniem danych)

Grupy na Facebooku nie są dostępne (logowanie, prywatność), więc używamy StockTwits: autorzy sami oznaczają wpisy
„Bullish” (na wzrost) lub „Bearish” (na spadek). Historii nie da się pobrać wstecz, więc bot zbiera ją od 24.12.2026.

**Zbieranie** (po każdej sesji, 20 spółek z listy bota): wpisy z 24 godzin do zamknięcia sesji w Nowym Jorku (16:00),
liczba na wzrost, na spadek, wszystkich; do 6 stron po 30 wpisów (zaznaczamy, gdy nie sięgnęliśmy początku okna).
Nastrój dnia = na wzrost / (na wzrost + na spadek). Zmiana nastroju = nastrój dnia minus średnia tej spółki z 20 dni.

**P1 „echo” (opis)**: średni nastrój w dni, gdy spółka rosła ponad SPY, i w dni, gdy spadała poniżej SPY.

**P2 „czy nastrój wyprzedza kurs”** (ocena po co najmniej 60 sesjach): dzielimy dni spółek na trzy równe grupy według
zmiany nastroju. Wynik = zwrot spółki ponad SPY następnego dnia (zamknięcie do zamknięcia) i przez 5 kolejnych sesji.
**Zaliczone**, gdy różnica (najwyższa grupa − najniższa grupa) dla następnego dnia ma 95% przedział z losowania całych
dni, który nie obejmuje zera, a różnica jest większa niż koszt 0,1%. Kierunek dowolny: ujemny wynik oznacza, że tłum
się myli (sygnał przeciwny). P2 dla 5 sesji tylko do opisu.

**P3 „tłum wpisów”**: to samo co P2, ale grupy według liczby wpisów względem średniej spółki z 20 dni (nagłe
zainteresowanie). Ta sama ocena.

Dwie próby (P2, P3): przy samym przypadku jedna może wyjść „zaliczona” w 1 na 10 przypadków; zaliczenie to tylko
kandydat do dalszej obserwacji. Wynik nie zmienia bota ORB.
