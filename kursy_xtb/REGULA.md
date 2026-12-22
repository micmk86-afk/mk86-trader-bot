# Test strategii z kursów na kanale XTB Polska (zapisane 22.12.2026, przed wynikami)

Źródło: napisy lekcji z playlist „Kurs Price Action z Marcinem Tuszkiewiczem” (lekcje 1–4),
„Kurs VSA z Rafałem Glinickim” (lekcje 1–5), „Kurs Ichimoku z Grzegorzem Moskwą” (lekcje 1–3).
Dane: dzienne notowania 261 spółek i ETF-ów z USA (data-daily/, 12.2016–12.2026), ceny skorygowane o dywidendy i splity.
Uwaga: lista spółek to dzisiejsze spółki (zawyża wyniki wszystkich strategii, także „kup i trzymaj”).

## S1. Trend według Price Action (Tuszkiewicz), tylko kupno
- Szczyt/dołek lokalny: świeca, której maksimum (minimum) jest najwyższe (najniższe) z 2 świec przed i 2 po.
- Kupno po otwarciu następnego dnia, gdy cena ZAMKNIĘCIA przebija ostatni szczyt lokalny,
  a ostatni dołek jest wyżej niż poprzedni (dołki i szczyty coraz wyżej = trend wzrostowy).
- Wyjście po otwarciu następnego dnia, gdy cena zamknięcia spada poniżej ostatniego dołka
  („ostatni potwierdzony dołek” – załamanie trendu wzrostowego).

## S2. Formacje barowe z wybiciem (Glinicki): Inside bar i Outside bar, w obie strony
- Inside bar: świeca 2 mieści się w całości w świecy 1. Outside bar: świeca 2 obejmuje całą świecę 1.
- Wejście tylko, gdy świeca 3 (ta zaraz po) wybija maksimum (kupno) lub minimum (sprzedaż) świecy-matki
  (Inside: świeca 1, Outside: świeca 2); cena wejścia = poziom wybicia lub otwarcie, jeśli otwarcie jest już za nim.
- Stop-loss po drugiej stronie świecy-matki. Cel nie został podany w kursie: przyjmuję 2R, a najpóźniej wyjście
  po 10 sesjach po cenie zamknięcia. Gdy w jednej świecy padają i stop, i cel, liczy się stop.
- Filtr wolumenu z kursu jest opisowy (ocena „na oko”), więc w teście go nie ma.

## S3. Ichimoku (klasyczne ustawienia 9/26/52, wykres dzienny), tylko kupno
- Kupno po otwarciu następnego dnia, gdy zamknięcie jest nad chmurą, Tenkan > Kijun
  i zamknięcie jest wyższe niż 26 sesji wcześniej (Chikou nad ceną).
- Wyjście po otwarciu następnego dnia, gdy zamknięcie spada poniżej Kijun.

## Koszty
- Konto USD: 0,05% na stronę. Konto XTB w PLN: dodatkowo 0,5% na stronę (przewalutowanie).

## Werdykt
- S2: średni wynik na transakcję w R po kosztach (konto USD) > 0, dolna granica 95% przedziału (bootstrap po dniach) > 0
  i wynik dodatni w obu połowach (2017–2021 i 2022–2026).
- S1 i S3: średni zysk na transakcję po kosztach > 0 z dolną granicą przedziału > 0 ORAZ portfel po równo we wszystkie
  spółki (gotówka, gdy nie ma pozycji) ma wyższy wskaźnik Sharpe niż „kup i trzymaj” te same spółki w obu połowach.
- Strategia, która przejdzie, trafia do bota tylko jako papierowy sygnał.
