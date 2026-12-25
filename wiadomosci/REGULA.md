# Czy wiadomości mówią, kiedy kupić lub sprzedać ETF? (reguła zapisana 25.12.2026, przed liczeniem)

**A. Historia (GDELT, od 2017):** dzienny średni „ton” wiadomości dla zapytania "stock market" (świat, po angielsku)
oraz liczba artykułów. Sygnały liczone na zamknięciu dnia, użyte od następnej sesji:
1. ton w najniższych 10% z ostatnich 250 dni („bardzo złe wiadomości”) → kup SPY na 5 i 20 sesji;
2. ton w najwyższych 10% („bardzo dobre wiadomości”) → sprzedaj (czyli: czy potem jest gorzej niż zwykle);
3. liczba artykułów w najwyższych 5% (panika w mediach) → kup na 20 sesji.
Miara: średni zwrot SPY (i ACWI) po sygnale minus średni zwrot w każdym innym dniu, w tym samym okresie.
**Zaliczony,** gdy różnica ma właściwy znak w obu połowach okresu (2017–2021, 2022–2026), dolna granica przedziału
(bootstrap blokami 20 dni, 99% ≈ 95% po korekcie na 5 par sygnał–okres) jest po właściwej stronie zera,
a przewaga po kosztach (1% za wejście i wyjście w ETF) jest dodatnia.

**B. Na bieżąco (od 26.12.2026):** codziennie po sesji nagłówki z kanałów Yahoo Finance dla SPY, VT, VWCE, QQQ,
ocena nastroju prostym słownikiem słów pozytywnych i negatywnych (bez AI, żeby wynik był powtarzalny),
zapis w wiadomosci/dane. Ocena po 60 sesjach (marzec 2027): korelacja nastroju dnia z ruchem następnego dnia
i tygodnia, z przedziałem ufności. Do tego czasu nastrój jest tylko informacją, nie sygnałem.
Bot nigdy sam nie kupuje ani nie sprzedaje.
