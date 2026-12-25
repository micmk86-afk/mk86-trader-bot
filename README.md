# mk86-trader-bot

Bot wysyła **papierowe** sygnały kupna i sprzedaży na Telegram (@mk86_trader_bot), a gdy Telegram nie działa, na WhatsApp. Nie składa żadnych zleceń i nie używa prawdziwych pieniędzy.

## Co robi
| Kiedy | Co |
|---|---|
| dni robocze, sesja USA (ok. 15:45–21:30 czasu PL), co 10 min | **ORB**: wybicie zakresu otwarcia na 20 spółkach. KUPNO z ceną, stop-lossem, celem i liczbą akcji przy ryzyku 50 USD, potem SPRZEDAŻ z wynikiem |
| po zamknięciu, raz w miesiącu | **rotacja ETF**: 3 ETF-y z najlepszym 12-miesięcznym momentum |
| dni robocze, przed otwarciem (ok. 15:07 czasu PL) | **nastroje**: nagłówki Yahoo Finance i StockTwits dla 20 spółek, zapis w `paper/sentiment.json`. Każdy sygnał KUPNO też podaje nastrój |
| piątek wieczorem | **podsumowanie** dziennika `paper/ledger.json` |
| 28. dzień miesiąca (pierwszy 28.01.2027) | **werdykt**: TAK / CZEKAJ / NIE według reguły z [DECYZJA.md](DECYZJA.md) |

## Uruchomienie
1. Settings → Secrets and variables → Actions → New repository secret:
   - `TELEGRAM_BOT_TOKEN`: token od @BotFather
   - `TELEGRAM_CHAT_ID`: numer Twojego czatu (od @userinfobot)
   - opcjonalnie WhatsApp: `WHATSAPP_PHONE` + `CALLMEBOT_APIKEY`
2. Actions → **paper-signals** → Run workflow → `summary`: na Telegram powinno przyjść podsumowanie.
3. Dalej harmonogram działa sam. Bot zna święta i krótsze sesje giełdy w USA (`harmonogram_czas.py`, lata 2026–2027). Sygnały zaczynają się zwykle o 15:45 czasu polskiego, a w tygodniach, gdy USA i Europa zmieniają czas w różne dni (marzec, koniec października), o 14:45. Wyłączenie: Actions → paper-signals → Disable workflow.

## Wyniki testów
Szczegóły w [WYNIKI.md](WYNIKI.md).

**Żadna strategia nie pokonała w powtarzalny sposób zwykłego trzymania ETF-u na S&P 500.** Dotyczy to ok. 7 400 transakcji ORB (średnio −0,06R, a z kosztami XTB w PLN −1,17R) oraz ok. 45 000 transakcji RSI(2) i kupowania spadków. Rotacja ETF wyprzedziła SPY tylko od 2022 roku.

Dlatego sygnały są papierowe: żeby sprawdzić je na żywo, zanim ktokolwiek zaryzykuje pieniądze. Wiedza o platformach i brokerach jest w [WIEDZA.md](WIEDZA.md).

## Pliki
- `backtest.py`: test ORB na świecach 5-minutowych (`python3 fetch.py`, potem `python3 backtest.py`)
- `strategies.py`: strategie dzienne (`python3 fetch.py --range 10y --interval 1d --list daily.txt --out data-daily`)
- `paper.py`: sygnały papierowe (`orb`, `rotation`, `summary`)
- `sentiment.py`: nastroje z wiadomości i mediów społecznościowych (tylko obserwacja, patrz DECYZJA.md)
- `verdict.py`: miesięczny werdykt, czy warto wpłacić prawdziwe pieniądze
- `notify.py`: Telegram, a jako zapas WhatsApp (CallMeBot lub Cloud API)
- `.github/workflows/paper-signals.yml`: harmonogram

Nie jest to porada inwestycyjna.

Ostatni test automatyczny: zobacz `status/last-run.txt`.

## Dane 5-minutowe i statystyki spółek
- `zbieraj_5m.py` (workflow `dane-5m`, po każdej sesji) dopisuje sesję do `data-5m/RRRR-MM-DD.csv.gz`, bo Yahoo trzyma tylko ~60 dni.
- `statystyki_spolek.py` przelicza z tego `paper/odds.json`: odsetek zyskownych transakcji ORB osobno dla każdej spółki
  (od 30 transakcji), inaczej dla jej branży. Z tego bierze wiadomość KUP.
- `python3 paper.py statystyki` wysyła zestawienie spółek, wynik papieru i warianty stopu 10% / 15%.

## Asystent planu IKE/IKZE (`ike.py`)
- Codziennie rano (workflow `paper-signals`, zadanie `ike`): w dniu wpłaty (domyślnie 10., albo pierwszy dzień roboczy po nim)
  wysyła, co kupić za 500 zł: 25% VWCE (akcje świata), 35% ETFBTBSP (polskie obligacje), 40% ETFBCASH (gotówka w złotych; od 25.12.2026 zamiast XEON).
  Wpłaty idą najpierw tam, gdzie brakuje do podziału. Ostrzega przy spadku portfela o 5% i 10% od szczytu.
- Ustawienia i stan: `paper/ike.json` (tworzony przy pierwszym uruchomieniu). Stan portfela: zadanie `ike-stan`.
- Testy: `tests/` (uruchamiane przez workflow `testy`). Porównanie z innymi projektami: `PORÓWNANIE.md`.

## Rekomendacje „Top Picks 2027” kontra WIG (`top_picks/`)
- Listy biur DM BOŚ, Erste Group i BM mBanku (z artykułów BiznesRadar.pl) śledzone na papierze przez cały 2027 rok:
  równe kwoty, z dywidendami, po kosztach, kontra WIG. Reguły zapisane z góry: `top_picks/REGULA.md`.
- Raport na Telegramie 1. dnia każdego miesiąca (zadanie `toppicks`), werdykt 1.01.2028. Zamknięcie WIG zapisuje
  codziennie workflow `dane-5m` (`top_picks/wig.json`), bo Yahoo nie podaje historii indeksu.

## Komendy na Telegramie (`komendy.py`, workflow `komendy`)
/stan, /wynik, /ike, /toppicks, /pomoc — bot odpowiada tylko w swojej grupie, z opóźnieniem do ok. 10 minut.
Po każdej sesji alarm, gdy bot ORB nic nie sprawdził. W soboty porównanie transakcji papierowych z backtestem.
Wyniki pomysłów z listy: `POMYSLY.md`, `ike_historia/`, `ulepszenie_orb/WYNIKI.md`, `strategie_c/`.

## Rachunek prawdopodobieństwa, rynki świata, wykresy (24.12.2026)
/szanse – wartość oczekiwana, godziny i dni tygodnia, rozkład dni, symulacja miesiąca, kryterium Kelly'ego.
/rynki – panel rynków świata (też codziennie przed otwarciem w USA). /dziennik – CSV z transakcjami.
Piątek: wykres tygodnia. Co tydzień kopia stanu (Actions > kopia > Artifacts). Test cech: `ulepszenie_orb/cechy.py`.

## Sklepy w Polsce a giełda (24.12.2026)
`sklepy/`: reguły (REGULA.md), dane o sprzedaży z Eurostatu (workflow sklepy, co miesiąc), analiza i WYNIKI.md.
Żaden wzór kupna ani sprzedaży nie przeszedł testu.

## Laboratorium, plan i wnioski (25.12.2026)
- `lab.py` + `lab/`: ciche laboratorium na papierze (krypto, akcje, ETF-y, CFD, opcje teoretyczne) ze stanem rynku, losowym
  „bliźniakiem”, przyczynami strat, tygodniami wyników spółek (SEC), pewnością zysku, IKE na papierze i nastrojami. Bez wiadomości.
- `CZEGO_POTRZEBA.md`: co w wykresach naprawdę coś znaczyło, czego potrzebuje trader i bot, jak sprawdzam pomysły.
- `godzina/`, `plan5/`, `plan6/`, `waluty_miesiace/`: obliczenia planu (ETFBCASH, IKZE, udział akcji, zabezpieczenie walutowe,
  dłuższa historia) i test sezonowości kursów.
- `dane/`: prawdziwe stopy NBP (static.nbp.pl) i inflacja GUS (bdl.stat.gov.pl).
- `narzedzia/sprawdz_rejestr.py`: czy przy każdym wpisie w rejestr.json reguła trafiła do git przed wynikiem.
