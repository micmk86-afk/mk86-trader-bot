# Trzy obliczenia (25.12.2026, reguły: REGULA.md). IKE bez zmian – decyzja należy do właściciela.
**A. Ile akcji mieści się w limicie 10% (plan z ETFBCASH, prawdziwe stopy NBP, 172 okna 5-letnie):**
| akcje | okna > 10% | największy spadek | mediana | realnie ponad inflację |
|---|---|---|---|---|
| 25% (obecnie) | 0% | −7,9% | 34 085 zł | +8,0% |
| 30% | 0% | −8,2% | 34 556 zł | +9,4% |
| 35% | 0% | **−9,8%** (bez zapasu) | 34 993 zł | +10,5% |
| 40% | 37,8% | −11,6% | 35 386 zł | +11,8% |
Z celem zmienności 15% na akcjach mieści się 40% (spadek −9,0%), ale mediana 34 413 zł – mniej niż zwykłe 30%.
Wniosek wstępny: 30% mieści się w tej jednej historii – ale patrz D: na wielu ścieżkach zapas jest tylko przy 25%.
**B. Cel zmienności na 7 nowych rynkach – ✅ 7 z 7.** Największy spadek zawsze mniejszy (EFA −37% wobec −61%, EEM −41% wobec −66%,
VNQ −34% wobec −73%, TLT −39% wobec −48%), Sharpe równy albo lepszy; zysk roczny zwykle ok. 0,3–1,6 pkt niższy (VNQ wyższy).
Sprawdzenie po fakcie: cel = mediana zmienności z całego okresu (poziom znany z góry, ale nie tworzy mniejszych spadków); gotówka liczona
na 0% (w praktyce coś zarabia, więc wynik raczej zaniżony); koszt zmian 0,02%. Najmocniejszy wynik projektu: zmienność mówi, ile ryzyka trzymać.
**C. Koszt z wykresu (Corwin-Schultz):** krypto 0,96%, akcje USA 0,50%, ETF USA 0,18%, ETF Europa 0,17%, GPW 0,67% (cały spread).
Ten estymator na świecach dziennych łapie zwykłe wahania, nie tylko koszt: dla płynnych rynków wyraźnie zawyża (prawdziwy spread dużych
spółek USA i BTC to setne części procenta). Nie używam go do zmiany kosztów w lab.py; prawdziwy koszt da tylko zapis cen z realnych zleceń.
**D. Zapas bezpieczeństwa (5 000 ścieżek 5-letnich z losowych kawałków historii):**
| akcje | szansa spadku > 10% | spadek „1 na 20” | mediana | zły wynik 1 na 20 |
|---|---|---|---|---|
| 20% | 0,6% | −7,6% | 33 941 zł | 31 551 zł |
| **25% (obecnie)** | **2,0%** | **−8,9%** | 34 353 zł | 31 717 zł |
| 30% | 6,2% | −10,4% | 34 792 zł | 31 759 zł |
| 35% | 16,4% | −12,1% | 35 182 zł | 31 768 zł |
**Wniosek: obecne 25% akcji to największy udział z zapasem (szansa przekroczenia limitu poniżej 5%).** 30% dałoby ok. +440 zł mediany
za trzy razy większą szansę przekroczenia limitu. Podział zostaje (reguła D dopisana przed liczeniem, wysłana razem z wynikiem).
**E. Prognoza w bocie przeliczona:** 10./50./90. percentyl z 5 000 ścieżek planu z ETFBCASH = 32 326 / 34 353 / 36 434 zł, czyli ok. +3,0% / +5,5% / +8,0% rocznie (wcześniej 3,4 / 5,0 / 6,5%, liczone dla XEON).
**F. Koszyk raz w miesiącu (trend 12 m + zmienność, 8 ETF-ów, 2007–2026) – ❌.** Cały okres: 5,45% rocznie, spadek −20,8%
(60/40: 8,12%, −31,4%). 2007–2016: 6,98% / −9,1% wobec 7,03% / −31,4% – prawie ten sam zysk przy trzy razy mniejszym spadku.
2017–2026: 3,95% / −20,8% wobec 9,23% / −21,0% – dużo mniej zysku, ochrona żadna (2022: akcje i obligacje spadały razem, a powroty
trendu były szybkie). Wniosek: ochrona trendem działa w powolnych bessach (2008), nie zawsze; kosztuje zysk w dobrych latach.
**G. Dłuższa historia 2002–2026 (225 okien) – wynik według reguły nieważny, bo przybliżenie obligacji okazało się złe.**
Według reguły (obligacje = IEF w zł): 34% okien ponad 10% przy każdym udziale akcji (20–30%), największy spadek −17 do −20%.
Przyczyna (sprawdzone po fakcie): dolar spadł w latach 2002–2008 z 4,15 do 2,02 zł, więc IEF w zł stracił 39% (w USD 24%).
Prawdziwy ETFBTBSP jest w złotych i takiego ryzyka nie ma.
Diagnostyka po fakcie (obligacje jako gotówka w zł + 1 pkt, bez kursu): 25% akcji – 0% okien ponad 10%, najgorszy spadek **−9,5%**
(cały krach 2007–2009 od szczytu, akcje w zł). Mieści się, ale blisko granicy; ta wersja zaniża wahania obligacji (2022: ETFBTBSP −14,5%).
Lekcja, która się powtarza: **największe ryzyko w części „bezpiecznej” to obca waluta** – kolejny argument za ETFBCASH i ETFBTBSP w złotych.
**H. Akcje z zabezpieczeniem walutowym zamiast VWCE (opis):** zabezpieczone – 33,1% okien ponad 10%, największy spadek −12,3%,
mediana 33 545 zł; VWCE z kursem – 0%, −8,0%, 33 976 zł. W panice złoty słabnie, więc akcje w obcej walucie amortyzują spadek.
**Wniosek (spójny z ETFBCASH): obca waluta pomaga w części akcyjnej, szkodzi w części bezpiecznej.** Obecny układ – VWCE bez
zabezpieczenia + ETFBTBSP i ETFBCASH w złotych – jest właściwy w obu miejscach.
**I. Sprawdzenie przybliżenia obligacji (IEF zamiast ETFBTBSP w symulacjach IKE):** prawdziwy ETFBTBSP jest notowany od 01.2022.
W tym okresie IEF był gorszy: największy spadek −18,3% wobec −14,5%; roczne zmiany 2023 +2,8% wobec +11,3%, 2024 −0,3% wobec +3,1%,
2025 +8,0% wobec +8,6%, 2026 −1,7% wobec +1,5%. Przybliżenie jest więc raczej ostrożne. Zastrzeżenie: w krachu 2008 obligacje USA
mocno zyskiwały, a polskie mogły chronić słabiej – tego nie da się sprawdzić bez danych ETFBTBSP sprzed 2022.
**J. Polskie obligacje zamiast IEF (rentowność 10-latek Polski, FRED/OECD 2001–2026, czas trwania 5).** Przybliżenie sprawdzone na
prawdziwym ETFBTBSP: 2023 +13,5% wobec +11,3%, 2024 +2,9% wobec +3,1%, 2025 +8,3% wobec +8,6%.
172 okna, plan 25/35/40 z ETFBCASH: **0% okien ponad 10%**, mediana 34 338 zł (z IEF 33 976), ale największy spadek **−9,3%**
(z IEF −8,0%). Ta sama metoda co w D (5 000 ścieżek) z polskimi obligacjami:
| akcje | szansa spadku > 10% | spadek „1 na 20” | mediana |
|---|---|---|---|
| 20% | 1,4% | −8,2% | 34 412 zł |
| **25% (obecnie)** | **4,3%** | −9,7% | 34 810 zł |
| 30% | 11,9% | −11,4% | 35 194 zł |
**Uczciwa aktualizacja D:** z bardziej realistycznymi (polskimi) obligacjami zapas przy 25% akcji jest cieńszy – ok. 4% szans na
przekroczenie limitu w 5 lat (nadal poniżej przyjętych 5%). Kto chce większego zapasu: 20% akcji (1,4%) kosztem ok. 400 zł mediany.
Decyzja właściciela; podział bez zmian.
**K. Plan dokładnie tak, jak prowadzi go bot** (wpłata dzielona proporcjonalnie do braków, bez sprzedaży; polskie obligacje z rentowności,
ETFBCASH na stopie NBP): 0% okien ponad 10%, największy spadek −9,3%, mediana 34 345 zł; ale **30,8% okien ze spadkiem ponad 9%**
(okna z krachem 2008). Przy kryzysie jak 2008 plan dochodzi blisko limitu 10% – alarm bota przy 7% jest więc potrzebny i na miejscu.
(Uproszczenie „cała wpłata do jednego funduszu” dawało −10,0%; bot dzieli proporcjonalnie, więc to nie dotyczy planu.)
**L. Podział części bezpiecznej (akcje 25%, wpłaty jak bot, polskie obligacje):**
| ETFBTBSP / ETFBCASH | historia: okna > 10% | historia: największy spadek | 5 000 ścieżek: szansa > 10% | mediana (ścieżki) |
|---|---|---|---|---|
| 15 / 60 | 0% | −8,1% | 1,9% | 34 383 zł |
| 25 / 50 | 0% | −8,0% | 2,5% | 34 504 zł |
| **35 / 40 (obecnie)** | 0% | −9,3% | 4,3% | 34 622 zł |
| 45 / 30 | 32,0% | −11,5% | 7,2% | 34 738 zł |
| 55 / 20 | 32,6% | −13,8% | 11,3% | 34 864 zł |
**Według reguły wybór = 35/40, czyli obecny podział.** Więcej obligacji dodaje ok. 120 zł mediany na każde 10 pkt, ale od 45% plan
przekracza limit (polskie obligacje traciły razem z akcjami, np. 2022). Kto chce większego zapasu przy prawie tym samym wyniku:
25/50 (2,5% szans, −120 zł mediany). Decyzja właściciela; podział bez zmian.
