# Analiza 102 filmów YouTube (+1 rolka Facebook) o handlu z Claude – 26.12.2026. To nie jest porada inwestycyjna.
Źródła: opisy i rozdziały wszystkich 102 filmów, pełne transkrypcje 10 najbardziej merytorycznych, 200 komentarzy z 10 filmów.
Rolki z Facebooka nie dało się pobrać (strona wymaga logowania) – pominięta. TubeAlfred bez kredytów, użyty Firecrawl (ok. 330 kredytów).

## Co jest w filmach (102)
| grupa | ile | przykłady | wartość dla nas |
|---|---|---|---|
| podłączanie Claude do brokera / TradingView / MT5 / Robinhood / IBKR / Alpaca | ~45 | lH5wrfNwL3k (1,9 mln wyśw.), vIX6ztULs4U, oQdkFPhqaGk | narzędzia; nie dają przewagi same w sobie |
| masowe testy strategii (tysiące wersji) | 11 | nLQhKkjkuWI (9000), z97PnFIPoFg (100 000), hKstXh-zT7c (10 000), uJOXkz3qgw8 | **najcenniejsze – metody i wyniki** |
| „dałem AI pieniądze” (wyniki na żywo) | 17 | tpUb4WSC968 (WSJ: **−30%**), M8QHS7l69eQ (+12% w 30 dni, 14 transakcji), x-Vc1qxWzl8 | za krótko na wnioski; WSJ: 90% strat z opcji |
| **wzorzec oszustwa** „bot arbitrażowy krypto, wdróż kontrakt, wpłać ETH, link tr.ee” | **14** | RsZAcYDbSPI, 9y7OxnMsSSw, R9psI7Bj2MI, Xme5iurbsJ0, N5_Guyc2fB0 | ⚠️ **nie używać** |
| dziennik i przegląd własnych transakcji | 4 | DDHFrOKR7S4, qh3AohVimGw, UFws7cwa46Q | potwierdza nasze /transakcja i /dyscyplina |
| krytyczne | 4 | Z9THivbJ2mI, TK9UVvSrKwU, iTY8Q449YNQ, a6lvFoEVupo | AI rozprasza, jeśli nie rusza Twojego prawdziwego problemu |
| pakiety „skills” (Day Trader, 11 skills) | 7 | JmdJoY23nAk, O0_bIdXMax8, tH9vqgtdCqo | „wehikuł czasu” 10 000 powtórek = Monte Carlo, które już mamy |

### ⚠️ 14 filmów o wzorcu oszustwa
wP4Wr3DWkoA, X7HZi5m0ha8, 3d9pSt4ZDJQ, I0kkFGon5Bk, R-Eyvj_Un5w, -Ob1zdlFO5s, N5_Guyc2fB0, 9y7OxnMsSSw, qEv9bBasaOg, R9psI7Bj2MI, RsZAcYDbSPI, Xme5iurbsJ0, Qi5gk-j6YRM, kjL7Vbg6pjs.
Cechy: „arbitraż między giełdami”, „wdróż inteligentny kontrakt i wpłać ETH”, zyski „$3 037 dziennie”, kod pod skróconym linkiem, kanały z nazwiskami
znanych traderów (Donchian, Druckenmiller, John W. Henry), komentarze w stylu „dzień 5 i mam 5,759 ETH”. To schemat kradzieży kryptowalut z wpłaconego portfela.

## Najlepsze informacje (sprawdzone u nas)
1. **Test „rzutu monetą” / losowego bliźniaka** – strategia musi zarobić więcej niż losowe wejścia z tymi samymi długościami. Mamy go od wcześniej; teraz w metody.py dla każdego testu.
2. **Sprawdzanie sąsiednich ustawień** – wynik, który znika po zmianie parametru o jeden krok, to przypadek (film: Supertrend 360% → 3%). Dodane: metody.sasiedzi.
3. **Test testera na danych o znanej odpowiedzi** – dodany (tests/test_metody.py).
4. **Dziennik badań i liczenie wersji** – mamy rejestr.json (107 wpisów) i korektę Bonferroniego.
5. **74% zysku znika po kosztach** (film bNevUiQe858) – u nas koszty są w każdym teście.
6. **„Rynek wzrósł 430% w 15 lat, każda strategia kupna wygląda dobrze”** (komentarz, 331 polubień) – dlatego porównujemy z kupnem i trzymaniem oraz z losowym bliźniakiem.
7. **Testy LLM na przeszłości są skażone** (komentarz): model zna wiadomości z lat, które „przewiduje”. Nasze prognozy używają zwykłego modelu uczonego tylko na przeszłości.
8. **Kopiowanie polityków** – ujawnienia z opóźnieniem do 45 dni; nasze wcześniejsze kopiowanie 13F miliarderów też nie dało przewagi.

## Wyniki testów pomysłów z filmów (youtube/WYNIKI.md): 0 z 6
Odwrót do średniej najbliżej (20/30 rynków, p = 0,049), „trzy średnie” Groka działają tylko na Nasdaqu, przerwa po 3 stratach szkodzi strategii.

## Rolka „Grok Bot / Signal Room” (Facebook, zrzut od właściciela, 26.12.2026) – ⚠️ nie do użytku
Oznaczona przez Facebooka „Treści utworzone przez SI”, komentarze wyłączone, w rogu „PAPER SESSION” (czyli to nawet nie są prawdziwe pieniądze).
Pokazuje memecoiny Solany (PEPECLAUS, MILKY, FIONA, BUST), +88 USD na koncie 327 USD; liczby się nie zgadzają (np. 37,9% przy 1,37×), napisy na wykresie są nieczytelne jak w obrazkach z AI.
„Grok Bot” to prawdziwa usługa xAI (agenci do pracy biurowej), ale jej oficjalny katalog nie ma żadnego bota handlowego ani kategorii finanse (sprawdzone 26.12.2026);
filmy „Grok bot trading” prowadzą do skróconych linków i mają komentarze-boty – ten sam wzorzec co 14 filmów oszustw wyżej.
Nic z tego nie przyda się projektowi poza ostrzeżeniem.
