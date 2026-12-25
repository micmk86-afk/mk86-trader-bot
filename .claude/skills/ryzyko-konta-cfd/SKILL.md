---
name: ryzyko-konta-cfd
description: Liczy ryzyko całego konta CFD w XTB (złoto, srebro, BTC, GBPJPY): szansę, że ruch cen zje bufor do stop-outu w 4 tygodnie (10 lat, 2 lata, rok; kontrola tygodniowa i codzienna), bufor potrzebny na 5% i 1% ryzyka, bezpieczny rozmiar pozycji, udział w ryzyku i koszt nocy z tabel XTB. Używaj, gdy ktoś podaje pozycje CFD, depozyt, kapitał albo pyta "czy XTB zamknie mi pozycje", "ile mogę otworzyć", "jak duże ryzyko konta". Nie składa zleceń i nie daje sygnałów kup/sprzedaj.
---

# Ryzyko konta CFD (XTB)

Skrypty: `skrypty/ocena.py` (szybka ocena), `skrypty/konto10.py` (pełny raport: kalibracja, walk-forward, model
t-Studenta, progi stop-out), `skrypty/dzienne.py` (korekta na ruchy w tygodniu), `skrypty/sciezka_roczna.py`
(szansa stop-outu po drodze w 13, 26 i 52 tygodni, bez trendu i z cudzymi prognozami cen), `skrypty/pobierz_dane.py` (świeże dane
z Binance i Stooq), `skrypty/testy.py`. Dane: `dane/weekly.csv` (10 lat tygodniowo), `dane/daily_1y.csv` (rok dziennie).

## Kroki
1. Zbierz od osoby: wartość każdej pozycji w PLN z xStation (minus = sprzedaż), kapitał własny i depozyt. Bufor =
   kapitał własny − próg stop-out × depozyt (w XTB próg zwykle 50%; niech osoba to sprawdzi). Nie proś o numer konta
   ani dane logowania.
2. **Pozycji nigdy nie zapisuj w repozytorium** (jest publiczne). Podawaj je w poleceniu albo w pliku w `prywatne/`
   lub w katalogu tymczasowym.
3. Najpierw `python3 skrypty/testy.py` (musi wypisać OK), potem:
   `python3 -I skrypty/ocena.py '{"gold": 5000, "silver": -3000}' 800`
   Dla pełnego raportu: w katalogu z `pozycje.json` uruchom `python3 -I skrypty/konto10.py dane/weekly.csv 800`
   (opcjonalnie zmienne EQUITY i MARGIN).
4. Dane starsze niż tydzień: `python3 skrypty/pobierz_dane.py dane` (sieć: Binance, Stooq), po czym ponów ocenę.

## Jak mówić o wyniku
- Najważniejsza liczba: **szansa wyczerpania bufora w 4 tygodnie** przy kontroli codziennej z ostatniego roku
  (najostrzejsza). Podaj obok 10 lat, żeby było widać rozrzut.
- Powiedz, ile bufora trzeba na 5% ryzyka i jaka część obecnych pozycji mieści się w tym ryzyku przy obecnym buforze.
- Gdy ktoś chce trzymać pozycje miesiącami: pokaż 13, 26 i 52 tygodnie **bez trendu** (`P_wyczerpania_dluzej_%`
  albo `sciezka_roczna.py`, scenariusz „dryf 0”). Trzymanie dłużej zawsze zwiększa szansę stop-outu po drodze, nawet
  gdy prognoza na koniec roku jest dobra: optymistyczna prognoza nie chroni przed spadkiem w środku drogi.
  Scenariusze „prognozy” to cudze prognozy cen, nie fakt.
- Pokaż, która pozycja daje najwięcej ryzyka (udział w ryzyku), i koszt nocy (CFD trzymane tygodniami płacą
  ok. 7–14% rocznie wartości pozycji).
- Zawsze uczciwie: przeszłość nie jest prognozą, luki cenowe (weekend, wiadomości) mogą dać więcej strat, wynik zależy
  od okresu. To nie jest porada inwestycyjna; decyzja należy do osoby.
- Punkt odniesienia z planu: limit spadku 10% kapitału. Bufor poniżej 5% ekspozycji to zwykle bardzo wysokie ryzyko.
