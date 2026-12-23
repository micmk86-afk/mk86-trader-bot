# Lista pomysłów na ulepszenie projektu (spisane 23.12.2026)

Każdy pomysł przed wdrożeniem dostaje regułę testu zapisaną z góry (jak REGULA.md). Ocena szans to moje zdanie
na dziś, nie wynik. Status: „do testu”, „w teście”, „przeszedł”, „odrzucony”.

## A. Plan IKE/IKZE (Twoje prawdziwe pieniądze, tu jest największa wartość)
| # | Pomysł | Test / jak sprawdzimy | Szansa | Status |
|---|---|---|---|---|
| A1 | Podział 25/35/40 na historii od 2008 | najgorszy spadek < 10%? | wysoka wartość | **zrobione: nie zawsze** (−7,6% do −13,1%), ike_historia/WYNIKI.md |
| A2 | Przywracanie podziału raz w roku vs wpłatami | spadek i wynik obu wersji | średnia | **zrobione: bez różnicy**, wystarczą wpłaty |
| A3 | Obligacje detaliczne EDO/COI w części bezpiecznej | spadek i wynik | wysoka wartość | **zrobione: 20/80 z EDO jedyny w limicie 10% we wszystkich scenariuszach** — decyzja Twoja |
| A4 | IKE vs IKZE na 5 lat | liczby | wysoka wartość | **zrobione: IKZE trochę lepsze, o ile wypłata nie wpadnie w próg 32%** (ike_historia/ike_ikze.py) |
| A5 | Limit wpłat IKE/IKZE | — | prosty | **zrobione** (w wiadomości o wpłacie, grudniowe przypomnienie) |
| A6 | Miesięczny raport IKE | — | prosty | **zrobione** (pierwszy dzień roboczy miesiąca; bez inflacji — brak darmowego źródła danych) |
| A7 | Ostrzeżenie o zmianie kosztu ETF-u | — | niska | **odrzucone: brak darmowego źródła danych o TER**; sprawdzaj raz w roku na stronie ETF-u |

## B. Bot ORB (na razie nie zarabia, więc testy, nie wdrożenia)
| # | Pomysł | Test | Szansa | Status |
|---|---|---|---|---|
| B1 | Późne wejścia (po 10:00) | już zapisane w POZNE_WEJSCIA.md, ocena po 60 sesjach | niska/średnia | w teście |
| B2 | Filtr rynku SPY > średnia 20 | — | niska | **odpada** (+0,015R, niepewne); ponowne sprawdzenie na nowych sesjach |
| B3 | Filtr VIX < 20 | — | niska | **odpada** (−0,069R) |
| B4 | Tylko spółki z dobrą historią | — | niska | **odpada** (−0,096R w drugiej połowie) |
| B5 | Bez dni makro | — | niska | **odpada** (za mało dni, 10); papier zapisuje dni makro do dalszej oceny |
| B6 | Wyjście po 60 min | — | niska | **odpada** (−0,058R) |
| B7 | Gra na spadek | — | niska | **odpada** (+0,037R, niepewne); ponowne sprawdzenie na nowych sesjach |

## C. Inne strategie do sprawdzenia na papierze
| # | Pomysł | Test | Szansa | Status |
|---|---|---|---|---|
| C1 | Top Picks 2027 biur maklerskich kontra WIG | top_picks/REGULA.md | niska | w teście |
| C2 | Rotacja ETF-ów | historia od 2003 | średnia | **minimalnie lepsza od SPY, spadek −48%**: nie do IKE (strategie_c/WYNIKI.md) |
| C3 | Spółki dywidendowe GPW | lista 10 spółek ustalona 23.12 | niska/średnia | **w teście 2027** (top_picks/) |
| C4 | Zakupy insiderów | — | niska/średnia | **odpadło wcześniej** (insider/WYNIKI.md) |
| C5 | Kup po spadku −10% | historia od 1993 | średnia | **odpada** (o 21% mniej niż wpłaty od razu) |

## D. Działanie bota i bezpieczeństwo
| # | Pomysł | Po co | Status |
|---|---|---|---|
| D1 | Komendy /stan, /wynik, /ike, /toppicks, /pomoc | szybki podgląd | **zrobione** (odpowiedź do ~10 min) |
| D2 | Alarm o przestoju bota | wiemy o awarii | **zrobione** (po każdej sesji) |
| D3 | Cotygodniowa zgodność papieru z backtestem | błędy liczenia | **zrobione**: dziś 19 z 21 zgodnych (2 drobne różnice cen Yahoo) |
| D4 | Ściąga do zlecenia XTB w wiadomości KUP (gdy kiedyś werdykt „TAK”) | szybkie wpisanie zlecenia | na przyszłość |
| D5 | Kopia danych poza GitHubem (np. Twój dysk, gdy komputer będzie dostępny) | bezpieczeństwo danych | na przyszłość |
| D6 | Osobny prywatny czat dla IKE | prywatność portfela | na życzenie |

## E. Wiedza i nauka
| # | Pomysł | Po co | Status |
|---|---|---|---|
| E1 | Lekcja tygodnia | nauka | **zrobione** (w piątkowym podsumowaniu) |
| E2 | Sprawdzanie nowych filmów i „strategii z internetu” zawsze tą samą metodą (reguła z góry, test, werdykt) | ochrona przed obietnicami | stała zasada |
