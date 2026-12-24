# Lista pomysłów na ulepszenie projektu (spisane 23.12.2026)

Każdy pomysł przed wdrożeniem dostaje regułę testu zapisaną z góry (jak REGULA.md). Ocena szans to moje zdanie
na dziś, nie wynik. Status: „do testu”, „w teście”, „przeszedł”, „odrzucony”.

## A. Plan IKE/IKZE (Twoje prawdziwe pieniądze, tu jest największa wartość)
| # | Pomysł | Test / jak sprawdzimy | Szansa | Status |
|---|---|---|---|---|
| A1 | Podział 25/35/40 na historii od 2008 | najgorszy spadek < 10%? | wysoka wartość | **zrobione: nie** (po poprawce 24.12 na cenach dziennych: −10,0% do −16,9%), ike_historia/WYNIKI.md |
| A2 | Przywracanie podziału raz w roku vs wpłatami | spadek i wynik obu wersji | średnia | **zrobione: bez różnicy**, wystarczą wpłaty |
| A3 | Obligacje detaliczne EDO/COI w części bezpiecznej | spadek i wynik | wysoka wartość | **zrobione: 20/80 z EDO ma najmniejsze spadki** (po poprawce 24.12: −6,3% w zł, −11,4% bez pomocy złotego) |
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

## Dodane 24.12.2026: 5 udoskonaleń i 10 ulepszeń bota
| # | Co | Gdzie | Status |
|---|---|---|---|
| 1 | Wykres tygodnia (krzywa wyniku bota z prowizją XTB, portfel IKE) | wykresy.py, piątek | zrobione |
| 2 | Prognoza IKE na koniec planu z widełkami (+3,4% / +5% / +6,5% rocznie) | ike.py, raport miesięczny | zrobione |
| 3 | Wynik IKE po inflacji (Eurostat HICP Polska) | ike.py | zrobione |
| 4 | Skąd wyniki: godzina wybicia, dzień tygodnia | statystyki_spolek.py, /szanse | zrobione |
| 5 | Kopia zapasowa co tydzień (artefakt GitHub, 90 dni) i kontrola spójności stanu | kopia.py, kopia.yml | zrobione |
| R1 | Wartość oczekiwana w każdej wiadomości KUP | notify.py | zrobione |
| R2 | Rozkład dni handlu (dni na plusie, najlepszy/najgorszy, seria strat) | /szanse | zrobione |
| R3 | Panel rynków świata (indeksy, VIX, obligacje, dolar, złoto, ropa, bitcoin, sektory) | rynki.py, rano i /rynki | zrobione |
| R4 | Tło rynku zapisywane przy każdej transakcji | paper.py, pole „kontekst” | zrobione |
| R5 | Symulacja miesiąca (losowanie całych dni): szansa straty, zły i dobry miesiąc | /szanse | zrobione |
| R6 | Kryterium Kelly'ego (ile ryzykować; przy ujemnej wartości: nic) | /szanse | zrobione |
| R7 | Ostrzeżenie o kilku pozycjach w jednej branży | wiadomość KUP | zrobione |
| R8 | Dziennik transakcji CSV do Excela | kopia.py, /dziennik | zrobione |
| R9 | Krzywa kapitału i obsunięcie konta papierowego | wykres tygodnia | zrobione |
| R10 | Test cech (luka otwarcia, RVOL, szerokość zakresu, VIX) z poprawką na wiele porównań | ulepszenie_orb/cechy.py | zrobione: żadna cecha bez pewnego wniosku; ponownie na nowych sesjach |

## Sklepy w Polsce a giełda (24.12.2026) – sklepy/WYNIKI.md
Spożywcze (Dino, Biedronka, Eurocash, Żabka), odzież (LPP, Pepco, VRG; dla porównania Inditex, H&M), elektronika
(Action, AB, MediaMarkt, Allegro) oraz sprzedaż w sklepach z Eurostatu od 2000 r.
- T1 sezonowość akcji (najlepsze miesiące z lat do 2013 sprawdzone od 2014): niezaliczona we wszystkich branżach;
  w odzieży najlepsze miesiące odwróciły się w najgorsze.
- T2 sygnał ze sprzedaży rok do roku: niezaliczony (w spożywczych wręcz szkodził).
- T3 stop 15%: ogranicza spadek do ok. −40%, ale w spożywczych i odzieży od 2010 r. kosztuje zysk – to ubezpieczenie,
  nie przewaga.
- Sezonowość samych zakupów jest silna i stała (grudzień +16% żywność, +24% nie-spożywcze, +52% elektronika), ale
  giełda zna ją z góry, więc nie daje sygnału kupna.

## Wprowadzone 24.12.2026
| Co | Gdzie | Wynik |
|---|---|---|
| Test niespodzianek (duży skok kursu ≥5 pkt ponad rynek, 31 spółek GPW, 2107 zdarzeń) | raporty/WYNIKI.md | niezaliczony: po skoku w górę ani w dół kurs nie „ciągnie dalej” ponad koszty |
| Bot kontra 5 000 USD w S&P 500 | wykres i podpis w piątek | zrobione |
| Polska w porannym panelu: inflacja i sprzedaż w sklepach rok do roku | /rynki | zrobione |
| Kalendarz dywidend 20 spółek z GPW | /dywidendy, co miesiąc z Top Picks | zrobione |
| Poprawka: Yahoo przy „całej historii” daje ceny miesięczne | ike_historia, raporty | spadki IKE przeliczone na cenach dziennych (DECYZJA.md) |
| Poprawka: Eurostat zmienił bazę inflacji (koniec serii 2015=100 w 2025) | ike.py | bot bierze serię z najświeższym miesiącem |

## Dziesięć zaawansowanych ulepszeń (24.12.2026)
| # | Co | Gdzie | Wynik |
|---|---|---|---|
| 1 | Warianty bota w cieniu (filtr rynku, 11:00, czwartki, spadki, limit portfela, środowisko) | cien/, piątek | liczone od 28.12, ocena po 60 sesjach |
| 2 | Strażnik danych (dzienne naprawdę dzienne, miesiące bez dziur) | straznik.py, testy co tydzień | od razu sprawdził wszystkie źródła |
| 3 | Rejestr wszystkich testów z liczbą prób | rejestr.json, /wiedza | 18 testów, 119 prób, 0 zaliczonych |
| 4 | Lista spółek bez błędu przeżywalności (skład S&P 500 z 2016) | przezywalnosc/ | dzisiejsi zwycięzcy +567% vs cały skład +240%; RSI<30 = 0 |
| 5 | Dzień decyzji Fed od 1994 | fed/ | działało 1994–2011 (+0,26%), od 2016 zniknęło (−0,08%) |
| 6 | Szacowany prawdziwy spread (Abdi–Ranaldo, świece 5-min) | spread/, piątek | 0,021% – w granicach założenia bota |
| 7 | ORB a środowisko rynku | cien/ wariant V6, pole „kontekst” | ocena po 60 sesjach |
| 8 | Ryzyko portfela (2 pozycje na branżę, stop −3R dziennie) | cien/ wariant V5 | ocena po 60 sesjach |
| 9 | Symulacja planu IKE na 5 lat | ike_historia/symulacja.py, DECYZJA.md | 25/35/40: 16% szans na spadek > 10%; 20/80 EDO: 0% |
| 10 | Comiesięczny raport wiedzy | raport_wiedzy.py, 1. dzień miesiąca, /wiedza | zrobione |

## Kolejne 10 (24.12.2026): pomoc przy IKE i porządek
| # | Co | Gdzie | Wynik |
|---|---|---|---|
| 1 | /podzial – symulacja dowolnego podziału | komendy.py, ike_historia/symulacja2.py | zrobione |
| 2 | EDO z prawdziwą inflacją (seria EDO1236: 5,35%, potem inflacja + 2%) | ike_historia/symulacja2.py | 20/80: 0% szans na spadek > 10%, mediana 34 890 zł |
| 3 | Lista zakupów przy wpłacie | ike.py (było) | już działało: dokupuje brakujące części |
| 4 | Koszt przewalutowania XTB 0,5% | DECYZJA.md | 25/35/40: ok. 207 zł w 5 lat; 20/80 EDO: ok. 64 zł; ETF akcji świata w zł na GPW: nie znaleziony |
| 5 | IKE czy IKZE | ike_historia/ike_ikze.py (było) | IKZE lepsze o 300–800 zł, chyba że wypłata wpadnie w próg 32% |
| 6 | Wczesne ostrzeżenie przy spadku 7% | ike.py | zrobione (było 5% i 10%) |
| 7 | Kryzysy w złotówkach | ike_historia/symulacja2.txt, /podzial | zrobione |
| 8 | Reguła zakończenia bota ORB | DECYZJA.md, verdict.py | po 60 sesjach i werdykcie NIE: koniec pojedynczych sygnałów |
| 9 | Tryb mniej wiadomości | /cisza | zrobione |
| 10 | Inflacja z nowego zbioru Eurostatu | ike.py, sklepy/pobierz_inflacje.py | prc_hicp_minr, dane do 11.2026 |

## Trzecia dziesiątka (24.12.2026)
| # | Co | Gdzie | Status |
|---|---|---|---|
| 1 | Plan krok po kroku na 11.01 (oba warianty) | PLAN_11_01.md | zrobione; czeka na wybór wariantu |
| 2 | Asystent IKE-Obligacje (EDO) | ike.py | po wyborze wariantu B |
| 3 | Przypomnienie o PIT i zwrocie z IKZE | ike.py, co roku w lutym | zrobione |
| 4 | /cel – ile wpłacać do celu | komendy.py, symulacja2.py | zrobione |
| 5 | Coroczny przegląd planu | ike.py, styczniowy raport | zrobione |
| 6 | Ile wyniku daje sam kurs walut | ike.py, /ike i raport | zrobione (liczone od pierwszej wpłaty) |
| 7 | Poduszka finansowa | PLAN_11_01.md, krok 0 | zrobione |
| 8 | Kurs IKE: 8 lekcji w piątki od 8.01.2027 | lekcje.py | zrobione |
| 9 | Kopia na Dysk Google | – | odrzucone przez właściciela |
| 10 | Porównanie ETF-ów akcji świata | ike_historia/ETF_PORÓWNANIE.md | VWCE zostaje (0,14%, 61 mld EUR) |

## Czwarta porcja (24.12.2026)
| # | Co | Gdzie | Status |
|---|---|---|---|
| 1 | Kalendarz wpłat do telefonu | /kalendarz (plik .ics z przypomnieniem) | zrobione |
| 2 | Potwierdzenie zakupu i poprawka kwot | /kupione | zrobione |
| 3 | Kamienie milowe i pasek do celu | ike.py | już było |
| 4 | Plan na kryzys zapisany zawczasu | /kryzys, w każdym alarmie spadku | zrobione |
| 5 | Porównanie z lokatą (założone 4%, po podatku) | raport miesięczny, /ike | zrobione; stopę można zmienić |
| 6 | Kontrola kosztów raz w roku (TER VWCE z justETF) | styczniowy przegląd | zrobione |
| 7 | Plan na 10, 20 i 30 lat | /horyzont | zrobione |
| 8 | Piątkowa linijka o IKE ze zmianą tygodnia | podsumowanie dnia | zrobione |

## Piąta porcja: niezawodność przed pierwszą wpłatą (24.12.2026)
| # | Co | Status |
|---|---|---|
| 1 | Przypomnienie o przelewie dzień roboczy przed wpłatą | zrobione |
| 2 | Próba generalna cen (dzień przed; 3 dni przed tylko przy problemie) | zrobione; skrypt tests/proba_generalna.py |
| 3 | Alarm na Telegramie, gdy zadanie na GitHubie się wysypie | zrobione (paper-signals, orb-live, komendy) |
| 4 | Święta GPW w terminach wpłat i kalendarzu | zrobione |
| 5 | /kwota 300 – jednorazowo inna wpłata | zrobione |
| 6 | Propozycja podwyżki wpłaty o inflację w styczniu | zrobione (decyzja właściciela) |
| 7 | /historia – CSV do Excela | zrobione |
| 8 | Prawdziwa cena zakupu w /kupione (VWCE 120@755,10) | zrobione |
| 9 | Warianty w cieniu w miesięcznym werdykcie | zrobione |
| 10 | Podsumowanie pierwszego kwartału (kwiecień 2027) | zrobione |

## Szósta porcja: 7 sektorów × 10 pomysłów (24.12.2026)
Zrobione: 1.3 (już było), 1.4 V7, 1.5→V9, 1.6 (już było), 1.7 V8, 1.8 seria strat, 1.9–1.10 /transakcja, 1.1–1.2 ORB
na DE40 i US500 w cieniu; 2.1–2.2 AI filtr (test + V9), 2.3 (filtry rynku V1/V6), 2.4 uczciwy.py, 2.5 (koszty XTB już
były), 2.7 małpa, 2.8 /slepe, 2.9 próg istotności, 2.10 KOLEJKA.md i /pomysl; 3.1 szacunek wyników z SEC, 3.3 i 3.7
w porannym skrócie, 3.5 archiwum GPW, 3.6 (jakość 5 min już była), 3.9 dziwne świece; 4.1 (już było), 4.2–4.5,
4.6 (już było), 4.7 /przerwa, 4.8 /emerytura, 4.9 /etf, 4.10 (wykres tygodnia już był); 5.1–5.10 dyscyplina.py;
6.1 /menu, 6.2 poranek, 6.5 pytania, 6.6 pytanie tygodnia, 6.7 (/cisza już była), 6.8 osobna grupa IKE (sekret),
6.9 (przegląd roku już był), 6.10 (WhatsApp od stycznia); 7.1 /status, 7.2 (ponawianie w pobieraniu już było),
7.3 (kopia --sprawdz co sobotę), 7.4 testy komend, 7.5/7.9 koszt 0 zł w /status, 7.6 /urlop, 7.8 requirements.txt,
7.10 instrukcja w PRZEWODNIK.md.
Czeka na właściciela: 3.2 (plik eksportu z xStation), 3.4 (streszczenia AI wymagają klucza API), 7.7 (prywatność stanu
IKE w publicznym repo – decyzja). Odpuszczone z powodem: 3.8 (dane o krótkiej sprzedaży nie są darmowe), 3.10 (baza
SQLite niepotrzebna przy tej ilości danych), 6.3/6.4 (wykres w sygnale i PDF spowolniłyby sygnały; jest wykres tygodnia).
