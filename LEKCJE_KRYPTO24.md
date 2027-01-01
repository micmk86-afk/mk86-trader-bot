# Lekcje z krypto24 – reguły na przyszłość (1.01.2027)

Krypto24 (papier, 26.12.2026–1.01.2027): 7 dób, 135 transakcji, −342 USD przy 1000 USD na transakcję, średnio −0,25%
na transakcję. Wyłączony na prośbę użytkownika. Informacja, nie porada inwestycyjna.

## Co poszło źle
1. **Za dużo transakcji.** Do 20 wejść na dobę na świecach 5-minutowych. Każda transakcja płaci koszt, a ruch w 5 minut
   jest zwykle mniejszy niż koszt. Im więcej transakcji, tym szybciej rosła strata.
2. **Za niski koszt w założeniach.** Przyjęte 0,1% na stronę; prawdziwy spread CFD na krypto w XTB jest wyższy, a nocne
   finansowanie nie było liczone. Prawdziwa strata byłaby większa niż na papierze.
3. **Na żywo bez zaliczonej historii.** Sprawdzian na 60 dniach świec 5-min nie dał przewagi, a trader i tak ruszył.
4. **Krótka historia.** Yahoo daje tylko ok. 60 dni świec 5-min – za mało, żeby cokolwiek rozstrzygnąć (moc.py).
5. **Short i long naraz na przecięciu średnich** – na szumie reguła co chwilę zmienia zdanie.

## Reguły, których od teraz pilnuję przy każdej nowej strategii
- **R1 – Koszt z koszty.py albo wyższy, nigdy niższy.** Dla krypto co najmniej 0,5% na stronę, dopóki nie ma zmierzonego spreadu.
- **R2 – Próg kosztu:** przed testem liczę średni ruch ceny w czasie trzymania; gdy jest mniejszy niż 3 × koszt rundy,
  strategii nie testuję – z góry przegrywa.
- **R3 – Limit częstotliwości:** nie więcej niż kilka transakcji na instrument w miesiącu, chyba że historia z kosztami pokaże inaczej.
- **R4 – Najpierw historia, potem żywo:** na papier na żywo trafia tylko strategia zaliczona na historii (reguła zapisana
  przed liczeniem, Holm/Bonferroni, koszty), a ostateczne sprawdzenie robi jednorazowo sejf (SEJF.md).
- **R5 – Minimum danych:** co najmniej tyle transakcji, ile każe moc.py; inaczej werdykt „nie da się rozstrzygnąć”, nie start.
- **R6 – Hamulec na żywo:** strategia na papierze jest wyłączana, gdy po co najmniej 100 transakcjach średnia po kosztach
  jest ujemna i wyraźnie (moc.werdykt = „brak”, wynik wyraźnie ujemny). Nie czekam do końca okresu próbnego.
- **R7 – Porównanie z trzymaniem:** zysk liczy się tylko ponad to, co dałoby zwykłe trzymanie tego samego instrumentu.
- **R8 – Prawdziwe pieniądze:** żadna strategia krótkoterminowa nie dostaje prawdziwych pieniędzy; plan IKE/IKZE jest zamrożony.
- **R9 – Wynik z jednego instrumentu to nie przewaga** (dopisane po teście mniej_popularne, 1.01.2027): gdy ponad połowę
  zysku daje jedna moneta lub ETF, liczę wynik bez niej i oceniam strategię po tym.
- **R10 – Pozycje trzymane przez noc na CFD:** doliczam finansowanie nocne albo wyraźnie piszę, że go nie ma.

## Lekcje z debiutów giełdowych (debiuty/, debiuty5/, 1.01.2027) – wpięte w bota (ostrzezenia.py)
- **R11 – Nie kupuję debiutów krócej niż rok na giełdzie.** 78% debiutów z USA 2022–2026 jest na stracie, typowo −76%.
- **R12 – Słaby pierwszy miesiąc = omijam.** Jedyny sygnał, który przeszedł test (t = 3,57), działa jako ostrzeżenie, nie jako sygnał kupna.
- **R13 – Nie gonię „gorących” zwycięzców** (ponad +200% w rok): w kolejnym roku średnio gorsi od indeksu, szczyty dziś 30–70% niżej.
- **R14 – Spółki groszowe (< 5 USD) tylko jako ciekawostka** – to one najczęściej tracą 90–100%, a ich rzadkie hity są nie do przewidzenia.
- W bocie: /sprawdz pokazuje te ostrzeżenia; /kup (portfel na niby) przy ostrzeżeniu wymaga drugiego, świadomego kroku („/kup X kwota !”).
- **R15 – Emisje i ostrzeżenia giełdy to czerwone flagi** (wiadomosci_debiuty/, test na 562 debiutach): spółka z nową emisją
  akcji albo ostrzeżeniem giełdy w ostatnim roku – omijam. Sprawdzam: /wiadomosci TICKER.
- **R16 – Scalenie akcji (reverse split) = czerwona flaga** (sygnaly_sec/, t = −3,09): 92% takich debiutów przegrało potem z indeksem.
  Koniec lock-upu i zakupy zarządu nie dały sygnału, na którym da się zarabiać.
