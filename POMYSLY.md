# Lista pomysłów na ulepszenie projektu (spisane 23.12.2026)

Każdy pomysł przed wdrożeniem dostaje regułę testu zapisaną z góry (jak REGULA.md). Ocena szans to moje zdanie
na dziś, nie wynik. Status: „do testu”, „w teście”, „przeszedł”, „odrzucony”.

## A. Plan IKE/IKZE (Twoje prawdziwe pieniądze, tu jest największa wartość)
| # | Pomysł | Test / jak sprawdzimy | Szansa | Status |
|---|---|---|---|---|
| A1 | Podział 25/35/40 sprawdzony na dłuższej historii (od 2008, z kryzysami), na danych zastępczych dla młodych ETF-ów | najgorszy spadek < 10%? | wysoka wartość | do testu |
| A2 | Zasada „przywracaj podział raz w roku” vs tylko wpłatami | spadek i wynik obu wersji w historii | średnia | do testu |
| A3 | Porównanie z obligacjami skarbowymi detalicznymi (EDO/COI) w części bezpiecznej | wynik po podatku i inflacji | wysoka wartość | do testu |
| A4 | IKE vs IKZE dla Ciebie: kalkulator ulgi w PIT, opłacalność na 5 lat | liczby dla Twojego dochodu | wysoka wartość | do testu |
| A5 | Przypomnienie o limicie wpłat IKE/IKZE na koniec roku | czy limit jest bliski | prosty | do zrobienia |
| A6 | Miesięczny raport IKE: wynik, wpłaty, inflacja, podatek przy wypłacie | — | prosty | do zrobienia |
| A7 | Ostrzeżenie, gdy koszt ETF-u (TER) lub kurs walut się zmieni | — | niska | do zrobienia |

## B. Bot ORB (na razie nie zarabia, więc testy, nie wdrożenia)
| # | Pomysł | Test | Szansa | Status |
|---|---|---|---|---|
| B1 | Późne wejścia (po 10:00) | już zapisane w POZNE_WEJSCIA.md, ocena po 60 sesjach | niska/średnia | w teście |
| B2 | Filtr rynku: handel tylko gdy SPY powyżej średniej 20 dni | nowe sesje, z góry ustalony próg | niska | do testu |
| B3 | Filtr zmienności: pomijać dni z VIX powyżej progu | jw. | niska | do testu |
| B4 | Tylko spółki z dobrą historią (własna skuteczność ≥ 45%, n ≥ 30) | test na nowych sesjach, nie na tych, z których wybrano | niska (ryzyko dopasowania) | do testu |
| B5 | Pomijanie dni ważnych danych makro (CPI, Fed) | z kalendarza makro.py | niska | do testu |
| B6 | Wyjście po czasie (np. 60 min) zamiast 15:55 | nowe sesje | niska | do testu |
| B7 | Szort (gra na spadek) przy przebiciu dołem | backtest + papier; w XTB to CFD, więc tylko dla wiedzy | niska | do testu |

## C. Inne strategie do sprawdzenia na papierze
| # | Pomysł | Test | Szansa | Status |
|---|---|---|---|---|
| C1 | Top Picks 2027 biur maklerskich kontra WIG | top_picks/REGULA.md | niska | w teście |
| C2 | Momentum ETF-ów raz w miesiącu (rotacja, już na papierze) | wynik vs VWCE | średnia | w teście |
| C3 | Spółki dywidendowe GPW kontra WIG | z góry ustalona lista | niska/średnia | do testu |
| C4 | Zakupy insiderów (dyrektorzy kupują akcje własnych spółek) | folder insider/, wynik vs rynek | niska/średnia | do testu |
| C5 | „Kup po dużym spadku” szerokiego rynku (np. −10% SPY) | historia + papier | średnia | do testu |

## D. Działanie bota i bezpieczeństwo
| # | Pomysł | Po co | Status |
|---|---|---|---|
| D1 | Komendy na Telegramie: /stan, /wynik, /ike | szybki podgląd bez czekania | do zrobienia |
| D2 | Alarm, gdy bot nie wysłał niczego w dzień sesji | wiemy od razu o awarii | do zrobienia |
| D3 | Cotygodniowe sprawdzenie zgodności papieru z backtestem (jak test_bez_przyszlosci) | wykrycie błędów liczenia | do zrobienia |
| D4 | Ściąga do zlecenia XTB w wiadomości KUP (gdy kiedyś werdykt „TAK”) | szybkie wpisanie zlecenia | na przyszłość |
| D5 | Kopia danych poza GitHubem (np. Twój dysk, gdy komputer będzie dostępny) | bezpieczeństwo danych | na przyszłość |
| D6 | Osobny prywatny czat dla IKE | prywatność portfela | na życzenie |

## E. Wiedza i nauka
| # | Pomysł | Po co | Status |
|---|---|---|---|
| E1 | Tygodniowa „lekcja” na grupie: jedna rzecz z wyników (co zadziałało, co nie i dlaczego) | nauka na własnych danych | do zrobienia |
| E2 | Sprawdzanie nowych filmów i „strategii z internetu” zawsze tą samą metodą (reguła z góry, test, werdykt) | ochrona przed obietnicami | stała zasada |
