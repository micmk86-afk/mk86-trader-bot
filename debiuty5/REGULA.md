# Debiuty z 5 lat (2022–2026), zwycięzcy i wiadomości – reguła zapisana PRZED liczeniem (1.01.2027)

Prośba: tabela wszystkich nowych spółek z 5 lat, ile przetrwało, ile na zysku i stracie, ile dałaby jedna kwota w każdą;
analiza zwycięzców (wykresy, wiadomości); czy da się przewidzieć kierunek i czy warto to śledzić.
Tylko historia, bez zleceń. Informacja, nie porada inwestycyjna.

## 1. Tabela (jak debiuty/REGULA.md, tylko dłużej)
- USA: prospekty 424B4 z SEC od X.2021 do XII.2026, pierwszy dzień notowań w Yahoo 1.01.2022–31.12.2026, bez SPAC-ów.
  GPW: lista rynku głównego z 25.12.2026 (+ 2 spółki dopisane ręcznie jak poprzednio), debiut 2022–2026.
- Dla każdej: cena po 1. dniu, teraz, wynik, największy spadek, indeks w tym czasie; 1000 zł w każdą (koszty z koszty.py).
- **Przetrwanie (szacunek):** spółki z prospektem IPO (424B4, bez SPAC-ów), które dziś nie mają tickera w SEC, liczę jako
  „już nie notowane” (upadłość, wycofanie, przejęcie). To przybliżenie – 424B4 składają też niektóre spółki już notowane.

## 2. Czy da się przewidzieć? (dwa testy, próg t > 2,9)
- **H1 – zwycięzcy roku:** spółki z co najmniej 504 sesjami; piąta część z najlepszym wynikiem w pierwszych 252 sesjach.
  Czy w kolejnych 252 sesjach były lepsze od indeksu (średnio, po kosztach)? To sprawdza „kupić zwycięzców teraz”.
- **H2 – pierwszy miesiąc:** czy wynik pierwszych 21 sesji przewiduje wynik od sesji 21 do dziś wobec indeksu
  (porównanie górnej i dolnej piątki, różnica średnich, t Welcha).
- Dane od 2024 r. są w sejfie (SEJF.md): ten pomysł otwiera sejf raz; testy są z góry ustalone, bez strojenia.

## 3. Zwycięzcy i wiadomości (opis, nie test)
- 10 najlepszych debiutów z 5 lat: czym się zajmują, jak wyglądał wykres (ile dni do szczytu, spadek od szczytu),
  nagłówki z GDELT (api.gdeltproject.org) wokół największego ruchu. Wiadomości traktuję jako opis „co się działo”,
  nie jako sygnał – sygnałem byłyby dopiero po osobnym teście z regułą zapisaną wcześniej.

## 4. Czego nie robię i dlaczego
- Nowe ETF-y, obligacje, opcje, CFD nie mają „debiutu” jak spółki (ETF-y zgłaszają się innym formularzem, opcje i CFD to
  instrumenty pochodne na już notowanych aktywach) – opisuję to w wynikach, bez liczenia.
