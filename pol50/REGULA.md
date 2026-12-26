# Szczyt i dół ±50%: jak na tym zarobić i od czego zależy spadek / krach (reguły zapisane 26.12.2026, 08:45 UTC, przed liczeniem)
Dane: Yahoo, dzienne, skorygowane. Indeksy: S&P 500 (od 1927), Nasdaq, DAX, FTSE, Nikkei, Hang Seng, Bovespa, KOSPI, Sensex (od 1990–1997), WIG (miesięcznie od 1991);
krypto: BTC, ETH; spółki: 30 dużych spółek USA i 15 z GPW (lista w test.py, w tym znane upadłe „gwiazdy” wciąż notowane: INTC, GE, C, AIG, F, BA, PYPL, BABA, NOK, WBA, CCL).
Uwaga z góry: spółki, które zbankrutowały i zniknęły z giełdy, nie są w danych (błąd przeżywalności) – wyniki dla spółek są zawyżone.
**P1. Kupno po spadku −50% od szczytu:** pierwszy dzień spadku ≥ 50% od szczytu (każda bessa osobno), trzymanie 1, 3 i 5 lat; porównanie z kupnem w dowolnym dniu
tego samego instrumentu. Podaję też: jak głęboko spadało dalej, ile procent nie wróciło do szczytu do dziś.
Zaliczony (dla grupy: indeksy / krypto / spółki), gdy średnia przewaga 3-letnia > 0, mediana przewagi > 0 i ≥ 60% zakupów na plus po 3 latach.
**P2. Sprzedaż po wzroście +50% od dołka:** pierwszy dzień wzrostu ≥ 50% od dołka (po spadku ≥ 30%); czy kolejny rok jest gorszy niż dowolny rok?
Zaliczony („warto sprzedać”), gdy średni wynik roku po sygnale < 0 i niższy od dowolnego roku w każdej grupie.
**P3. Od czego zależy krach / zysk (S&P 500, 1990–2026, miesięcznie):** dla każdego czynnika dzielę miesiące na 5 grup (kwintyle) i porównuję wynik
następnych 12 miesięcy oraz szansę spadku ≥ 20% w 12 miesiącach: (a) wzrost z 12 mies., (b) odległość od szczytu, (c) zmienność 1 mies., (d) VIX,
(e) zmiana stopy 3-mies. (^IRX) w 12 mies., (f) krzywa ^TNX−^IRX, (g) cena / SMA200. Czynnik „działa”, gdy różnica 12-mies. wyniku między
skrajnymi grupami ma |t| > 2,7 (Bonferroni dla 7 testów, t liczone na niezachodzących latach) i ten sam znak w 1990–2008 i 2008–2026.
**P4. Zamiana na zarobek:** tylko dla czynników, które przejdą P3: prosta reguła (więcej akcji, gdy czynnik dobry, mniej, gdy zły) a 60/40 stałe, 1990–2026, koszty 0,1%.

## Dopisek (26.12.2026, 08:55 UTC, przed liczeniem): P5. Ryzyko krachu widać – czy zmniejszanie pozycji przy dużej zmienności się opłaca?
Na każdym z 9 indeksów (od 1990) i BTC: udział w rynku = min(1, 15% / zmienność z 20 dni rocznie) (dla BTC cel 50%), reszta w gotówce 0%, zmiana raz w tygodniu,
koszt 0,1% od obrotu. Porównanie z trzymaniem całości. Zaliczony, gdy największy spadek mniejszy na ≥ 8 z 10 rynków ORAZ zysk na jednostkę ryzyka
(zysk roczny / odchylenie roczne) wyższy na ≥ 7 z 10.

## Dopisek 2 (26.12.2026, 08:46 UTC, przed liczeniem): P6. Czy wskaźniki ryzyka krachu działają też poza USA?
Na DAX, FTSE, Nikkei, Hang Seng, Bovespa, KOSPI, Sensex (od 1990–1997) i BTC, miesięcznie: szansa spadku ≥ 20% w ciągu 12 mies. w grupie „nerwowo”
a „spokojnie” dla: zmienności 1 mies. (najwyższy vs najniższy kwintyl) i ceny względem SMA200 (poniżej vs ≥ 5% powyżej).
Potwierdzony wskaźnik: szansa „nerwowo” ≥ 2× „spokojnie” na ≥ 6 z 8 rynków. Tylko potwierdzone wskaźniki trafią do miernika ryzyka w bocie (/ryzyko).

## Dopisek 3 (26.12.2026, 08:50 UTC, przed liczeniem): P8. Na czym się zarabia, gdy akcje mają krach?
W każdej bessie S&P 500 ≥ 20% od 2003 (szczyt → dno) liczę wynik: złota (GLD), obligacji USA 20+ lat (TLT), 7–10 lat (IEF), dolara w złotych (PLN=X),
franka w złotych (CHFPLN=X), WIG (gpw miesięcznie – tylko opis). „Bezpieczna przystań” = na plus w ≥ 75% bess i średnio > 0.
Potem: czy przystań kosztuje w dobrych latach (zysk roczny 2003–2026).

## Dopisek 6 (26.12.2026, przed liczeniem; prośba właściciela): P10. Siatka progów 10–90%: kiedy wejść, ile czekać, kiedy sprzedać
Te same instrumenty i grupy co P1. Dla każdego progu spadku od szczytu X ∈ {10,20,30,40,50,60,70,90}%: wejście w pierwszym dniu przekroczenia X w danej bessie.
Mierzę: wynik po 1/3/5 latach a dowolny dzień, dalszy spadek do dna, szansę powrotu do szczytu i medianę czasu powrotu (dni sesyjne), szansę na plus po 1 i 3 latach.
Wejście X „zaliczone” dla grupy jak w P1 (średnia 3-letnia > dowolny dzień, mediana przewagi > 0, ≥ 60% na plus po 3 latach).
Sprzedaż: dla tych samych wejść porównuję trzymanie 3 lat z „sprzedaj, gdy zysk od wejścia osiągnie Y” (Y ∈ {10,20,30,50,70,90}%, potem gotówka 0%, a jeśli Y
nie padnie – trzymaj do 3 lat). Próg Y „lepszy”, gdy średni wynik po 3 latach wyższy niż trzymanie z t (parami) > 2,9 (Bonferroni ~ 6 progów Y).

## Dopisek 4 (26.12.2026, 13:30 UTC, przed liczeniem): P7. Dokupowanie w spadku przy planie 500 zł/mies.
Dane miesięczne: S&P 500 (^GSPC od 1927, bez dywidend), WIG (gpw/wig_miesieczny.json), Nikkei (^N225 od 1990). Okna 10-letnie, start co miesiąc.
A: cała wpłata od razu w indeks. B: 80% wpłaty w indeks, 20% do rezerwy (gotówka 0%); gdy indeks ≤ −20% od dotychczasowego szczytu, cała rezerwa idzie w indeks.
C: 50% wpłaty w indeks, 50% do rezerwy; w miesiącu ze spadkiem ≥ 20% od szczytu dokładam z rezerwy 1 wpłatę, ≥ 30% – 2 wpłaty, ≥ 40% – 3 wpłaty (ile jest).
Wynik: wartość końcowa (indeks + rezerwa). Zaliczony, gdy B lub C ma wyższą medianę wartości końcowej niż A na wszystkich 3 rynkach. Ogólny test, nie zmiana IKE.

## Dopisek 5 (26.12.2026, 13:45 UTC, przed liczeniem): P9. Spółki po −50%: z zyskiem czy ze stratą?
Spółki USA z pol50/test.py. Sygnał jak P1 (pierwszy dzień ≤ −50% od szczytu). Zysk netto z SEC companyfacts (us-gaap NetIncomeLoss, dla spółek zagranicznych
ifrs-full ProfitLoss): ostatni roczny raport (10-K/20-F, FY) złożony PRZED dniem sygnału. Dane XBRL są od ok. 2009, więc wcześniejsze sygnały odpadają.
Zaliczony, gdy grupa „z zyskiem” ma ≥ 60% sygnałów na plus po 3 latach i medianę przewagi nad dowolnym dniem > 0, a grupa „ze stratą” wypada gorzej w obu miarach.

## Dopisek 7 (26.12.2026, 15:35 UTC, przed liczeniem): P11. Ochrona po wejściu w spadku
Wejścia jak w P10 przy progach 20/30/50% (wszystkie razem w każdej z 4 grup). Porównanie z trzymaniem 3 lat od dnia progu:
A: stop −15% od ceny wejścia (potem gotówka 0% do końca 3 lat); B: stop −25%; C: wejście dopiero po odbiciu +10% od najniższej ceny po progu
(trzymanie 3 lat od tego dnia; brak odbicia w 3 latach = gotówka 0%). Wariant zaliczony, gdy średni wynik 3-letni wyższy niż trzymanie z t (parami) > 2,9
w co najmniej 2 z 4 grup.
