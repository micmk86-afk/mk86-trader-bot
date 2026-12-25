# 6 testów pod plan i ryzyko (reguły zapisane 25.12.2026, przed liczeniem). IKE bez zmian: to tylko sprawdzenie.
Dane testów 1–3: dzienne zwroty w zł trzech części planu (VWCE, ETFBTBSP, XEON) z ike_historia/symulacja2.py, 03.2008–11.2026.
Okna 5-letnie zaczynane co miesiąc, wpłata 500 zł co miesiąc; „spadek” liczony na wartości jednostki (bez wpływu wpłat).
- **T1 filtr 12 miesięcy na części akcyjnej:** co miesiąc, gdy VWCE ma 12-miesięczny zwrot < 0, część akcyjna idzie do XEON,
  aż zwrot wróci > 0. Podział 25/35/40 przywracany co miesiąc. Zaliczony, gdy odsetek okien ze spadkiem > 10% jest niższy
  z filtrem, a mediana wyniku końcowego to co najmniej 99% wyniku bez filtra.
- **T2 przywracanie podziału (opis):** nigdy, co miesiąc, co rok, przy odjechaniu części o 5 pkt. Mediana wyniku, odsetek okien > 10% spadku.
- **T3 wpłaty co miesiąc a całość od razu (opis):** 30 000 zł od razu w 25/35/40 wobec 500 zł co miesiąc (czekające pieniądze w XEON):
  odsetek okien, w których całość od razu wygrywa, mediana różnicy, najgorszy wynik obu.
- **T4 mniej akcji, gdy rynek się waha:** SPY, QQQ, IWM 2005–2025 (ceny dzienne z wykresy_yt): waga = min(1, 15% / zmienność z 20 dni
  w skali roku), reszta w gotówce 0%, koszt 0,02% od zmiany wagi. Zaliczony, gdy dla SPY Sharpe wyższy i największy spadek mniejszy
  niż trzymanie w obu połowach (2005–2014, 2015–2025). Opis dla QQQ i IWM.
- **T5 tanie kraje:** 19 krajowych ETF-ów iShares (EWJ EWG EWU EWQ EWI EWP EWC EWA EWH EWS EWD EWL EWN EWK EWO EWZ EWW EWT EWY, ceny z dywidendami):
  na koniec każdego roku 3 najtańsze według ceny do średniej z 10 lat, trzymane rok; porównanie z wszystkimi po równo, lata 2007–2025.
  Zaliczony, gdy średnia roczna przewaga > 0, t > 2,64 (Bonferroni na 6 testów) i lepsze w ponad połowie lat.
- **T6 lata 90. na WIG (gpw/wig_miesieczny.json):** filtr 12 miesięcy (WIG albo gotówka 0%) wobec trzymania, osobno 1992–2004 i 2005–2025.
  Zaliczony (wniosek „trend tnie spadki” się trzyma), gdy największy spadek z filtrem jest mniejszy w obu okresach. Opis: koszt w zysku.
