# Dlaczego debiuty padają albo zarabiają – wiadomości ze zgłoszeń SEC (reguła PRZED liczeniem, 1.01.2027)

Prośba: „przeanalizować wnioski tych spółek, wiadomości i media: dlaczego padły i dlaczego mają zyski, porównać z innymi
spółkami i zrobić z tego system analizowania wiadomości, żeby nie tracić dużo pieniędzy”. Informacja, nie porada inwestycyjna.

## Źródło „wiadomości”
Oficjalne zgłoszenia spółek do SEC (data.sec.gov/submissions) – to twarde fakty, które media potem opisują. Kategorie:
- **R – rozwodnienie:** nowa emisja akcji po debiucie: formularze S-1, F-1, S-3, F-3, 424B3, 424B5, 424B7 (od 5. dnia po debiucie).
- **O – opóźnienie raportu:** NT 10-K, NT 10-Q, NT 20-F (spółka nie zdążyła z raportem).
- **G – ostrzeżenie giełdy:** 8-K z punktem 3.01 (np. cena poniżej 1 USD, niespełnione wymogi notowania).
- **U – upadłość:** 8-K z punktem 1.03. Tylko opis (za rzadkie na test).
Nagłówki Yahoo Finance (query1 search) – tylko do opisu i do systemu na żywo, nie do testu (brak historii).

## Próba
Debiuty z USA z debiuty5 (726 spółek, 2022–2026). Zdarzenia liczone w **pierwszym roku** (365 dni od debiutu).

## Testy (3, próg t Welcha > 2,9 – Bonferroni)
Spółki z co najmniej 300 sesjami. Wynik: od sesji 252 do 31.12.2026 wobec S&P 500, po kosztach 0,6%/str.
Dla każdej kategorii R, O, G: czy spółki ze zdarzeniem w 1. roku miały potem gorszy wynik niż spółki bez niego?
(Zdarzenie jest znane przed okresem wyniku – bez zaglądania w przyszłość.) Dane od 2024 w sejfie: ten pomysł otwiera sejf raz.

## Opis (bez testu)
Odsetek spółek z R/O/G/U wśród: przegranych (≤ −90%), średnich i zwycięzców (> 0%); porównanie z debiutami GPW nie jest
możliwe (inne źródło zgłoszeń). Nagłówki dla 10 zwycięzców i 10 przegranych.

## System
Wynik trafia do `wiadomosci.py`: dla dowolnej spółki z USA liczy R/O/G/U z ostatnich 12 miesięcy + nagłówki Yahoo ze słowami
ostrzegawczymi; ostrzeżenia tylko z kategorii, które przeszły test (reszta jako informacja). Wpięte w /sprawdz i /wiadomosci.
