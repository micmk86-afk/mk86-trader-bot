# Laboratorium tradingu na papierze (reguła zapisana 25.12.2026, przed liczeniem)
Osobny projekt testowy: **bot się nie zmienia, laboratorium nie wysyła wiadomości i nie składa zleceń.** Wyniki tylko w GitHubie.
Cel: zebrać informacje do większego projektu: jak rynek się zachowuje, które pomysły z wykresów pomagają, a które szkodzą, i gdzie.
**Rynki (waluty bez przewalutowania, każda transakcja = 1000 jednostek swojej waluty, budżet bez limitu):**
krypto 24h (USD): BTC ETH SOL XRP BNB DOGE; akcje USA (USD): AAPL MSFT NVDA AMZN TSLA META JPM XOM; ETF USA (USD): SPY QQQ IWM GLD TLT EEM;
ETF Europa (EUR): VWCE EUNL SXR8; GPW (PLN): PKO PKN PZU KGH CDR ALE LPP DNP i ETF WIG20TR.
**Rodzaje:** kupno (tylko na wzrost), CFD (na wzrost i na spadek, z kosztem finansowania 0,025% dziennie), opcja (kup call na wzrost,
put na spadek, ATM, 7 dni dla pomysłów godzinowych i 30 dni dla dniowych; wycena teoretyczna Blacka-Scholesa z historycznej zmienności,
koszt 4% premii). Koszty na stronę: krypto 0,1% / CFD 0,15%, akcje USA 0,05%, ETF USA 0,05% / 0,03%, ETF Europa 0,1% / 0,05%, GPW 0,2% / 0,1%.
**Pomysły krótkie (świece 1 h):** H1 przecięcie EMA9/21; H2 RSI(14) wraca z 30/70; H3 wybicie z 20 świec; H4 kup i sprzedaj naraz
(krypto co 6 h, giełdy na początku dnia); H5 powrót do średniej po wyjściu poza 2 odchylenia. Stop 1,5×ATR, cel 3×ATR, limit świec.
**Pomysły dniowe:** D1 trzy dni w jedną stronę (gra przeciwna, 5 dni); D2 przecięcie SMA20/50 (trend); D3 skrajny RSI(2) (powrót).
Stop 2×ATR, cel 4×ATR. Jedna otwarta pozycja na pomysł, kierunek i instrument.
**Pozycje długie:** na starcie (krypto 26.12, reszta 28.12.2026) na każdym instrumencie kupno, CFD na wzrost i CFD na spadek;
zamknięcie 29.01.2027 21:00 UTC.
**Liczymy:** transakcje, zyski, straty, „strata zamieniona na zysk” (pozycja była na minusie, a zamknęła się na plusie), sumy osobno w USD, EUR, PLN.
**Werdykt pomysłu (osobno dla kupna, CFD, opcji):** pomógł, gdy średnio po kosztach > 0 i t > 2; zaszkodził, gdy < 0 i t < −2;
inaczej bez znaczenia. Najpierw ta sama reguła na danych z ok. 2 lat (lab/HISTORIA.md), potem na żywo od startu (lab/STATYSTYKI.md,
odświeżane co 15 minut), na koniec lab/PODSUMOWANIE.md 29.01.2027. Pomysł „pomógł” w historii i na żywo idzie do listy przydatnych.

## Dodatki (reguły zapisane 25.12.2026, przed liczeniem)
- **Stan rynku przy wejściu** (ze świec dziennych instrumentu): *panika*, gdy zmienność z 20 dni > 1,5× mediany zmienności z roku;
  inaczej *trend wzrostowy* (cena > SMA50 i SMA20 > SMA50), *trend spadkowy* (cena < SMA50 i SMA20 < SMA50), w pozostałych *boczny*.
  Tabela wyników według stanu rynku i pomysłu.
- **Losowy bliźniak:** do każdej transakcji ten sam instrument, kierunek, stop, cel i limit świec, ale wejście w losowej świecy
  z tego samego okresu (ziarno stałe). Pomysł **bije losowanie**, gdy średnia różnica (pomysł − bliźniak) > 0 i t > 2.
  Pomysł, który nie bije losowania, nie trafia na listę przydatnych, nawet gdy „pomógł”.
- **Przyczyna straty:** *koszty* (cena poszła w dobrą stronę, ale koszty zrobiły stratę), *stop*, *czas*, *sygnał*.
- **Wyniki spółek (SEC, 8-K z pozycją 2.02):** akcje USA oznaczone „tydzień wyników”, gdy wejście wypada od 3 dni przed do 3 dni po
  publikacji; tabela: tydzień wyników a reszta.
- **IKE na papierze:** od 11.01.2027 co miesiąc 500 zł po zamknięciu dnia wpłaty: 25% VWCE (w zł po kursie EUR/PLN), 35% ETFBTBSP,
  40% ETFBCASH, przewalutowanie 0,5%; wynik, największy spadek, porównanie z prawdziwym kontem w bocie (lab/IKE_PAPIER.md).
- **Nastroje (lab/NASTROJE.md):** transakcje ORB na papierze (paper/ledger.json) z nastrojem „pozytywny” a pozostałe; wynik w R.
  Ocena dopiero przy co najmniej 100 transakcjach w każdej grupie: nastrój pomaga, gdy różnica > 0 i t > 2.

## Ulepszenia 26.12.2026 (zapisane przed wdrożeniem)
1. **Przedział 95%** przy każdym średnim wyniku w raportach (średnia ± 1,96 × błąd standardowy) – widać, co pewne, a co przypadkowe.
2. **Przewalutowanie XTB 0,5% na stronę** przy „kupnie” instrumentów w USD i EUR (konto w złotych). CFD bez zmian (przeliczany tylko wynik).
   Od tej chwili wyniki „kupna” na rynkach zagranicznych są niższe o ok. 1 pkt na transakcję – to realny koszt, nie pogorszenie pomysłu.
3. **Odczyt wykresów z zapisem prognoz** (odczyt_wykresow.py, raz dziennie): dla 8 rynków stan wykresu i historyczna szansa „wyżej za rok” w podobnym stanie;
   każda prognoza zapisana z datą w lab/wykresy_prognozy.json i oceniana po roku (trafność i wynik Briera wobec samej szansy bazowej).

## Zasada wyłączania (26.12.2026, zapisana przed wdrożeniem)
Dla każdej pary pomysł × rodzaj instrumentu (np. „H1 przecięcie średnich | opcja”) liczę transakcje w kolejności czasu. Po 30. transakcji:
jeśli średni wynik tych 30 po kosztach < 0 i t < −2, para zostaje **wyłączona**: jej kolejne transakcje nadal są zapisywane, ale nie wchodzą
do głównych tabel (tabela „Wyłączone” pokazuje je osobno, żeby było widać, czy wyłączenie było słuszne). Zasada działa tylko w jedną stronę
(nie włączamy z powrotem) i nie zmienia bota – to porządek w raporcie.
