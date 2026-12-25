# Reguła decyzji: ustalona 20.12.2026, przed pierwszym papierowym sygnałem

Ta reguła rozstrzyga, czy wpłacić prawdziwe pieniądze. Nie zmieniamy jej po zobaczeniu wyników, bo wtedy przestaje cokolwiek znaczyć.

## Co testujemy
- **ORB** z paczki day-trader-skill bez zmian: zakres 15 minut, stop w środku zakresu, cel 2R, zamknięcie do 15:55 NY. Testujemy na 20 spółkach (lista w `paper.py`), papierowo, przy ryzyku 50 USD na transakcję i koncie 5 000 USD.
- Nie przełączamy się na wariant, który najlepiej wyszedł w backteście. W teście walk-forward taki wybór się nie utrzymał (przegrał na nowych danych), więc byłoby to dopasowanie do szumu.

## Werdykt (`verdict.py`, co miesiąc 28-go, pierwszy 28.01.2027)
| Werdykt | Warunek |
|---|---|
| **TAK (mała kwota)** | co najmniej 250 zamkniętych transakcji, średni wynik po kosztach 0,02% > 0 z 95% przedziałem ufności całym powyżej zera, **i** konto papierowe pobiło SPY w tym samym czasie |
| **NIE** | 95% przedział ufności średniego wyniku po kosztach cały poniżej zera |
| **CZEKAJ** | wszystko inne |

Nawet przy „TAK”: tylko kwota, której stratę zniesiesz, tylko konto w USD (nie przewalutowanie PLN w XTB), dalej z limitem straty dziennej i nigdy na CFD.

## Ile to potrwa
Na 20 spółkach wypada ok. 10 sygnałów ORB na sesję, czyli ok. 200 transakcji miesięcznie.
- **Koniec stycznia 2027:** ok. 250–290 transakcji. To za mało, żeby pewnie wykryć przewagę +0,13R (szansa ok. 60%). Wykryje tylko bardzo dużą przewagę albo wyraźną stratę.
- Transakcje z jednego dnia są powiązane, co mniej więcej podwaja potrzebną liczbę. **Przewaga +0,2R:** ok. 2 miesiące. **+0,13R:** ok. 900 transakcji, czyli 4–5 miesięcy. **+0,05R:** ponad rok.
- **Rotacja ETF** zmienia się raz w miesiącu. Uczciwa ocena wymaga lat, nie miesięcy.

Backtest (7 436 transakcji) dał −0,06R. Najbardziej prawdopodobny styczniowy werdykt to więc „CZEKAJ” albo „NIE”.

## Dodane 20.12.2026: nastroje z wiadomości i mediów społecznościowych
`sentiment.py` zapisuje przy każdym sygnale KUPNO nastrój: nagłówki Yahoo Finance oraz odsetek byków i niedźwiedzi na StockTwits. Codziennie przed otwarciem zbiera też nastroje dla wszystkich 20 spółek.

**Nastroje nie zmieniają reguły powyżej.** Z darmowych źródeł nie ma historii, więc nie dało się ich przetestować wstecz. Werdykt pokazuje tylko średni wynik transakcji z nastrojem pozytywnym, neutralnym i negatywnym.

Pytanie dodatkowe, ustalone z góry: czy transakcje z nastrojem pozytywnym wypadają lepiej niż z negatywnym? Odpowiedź uznamy dopiero przy co najmniej 100 transakcjach w każdej grupie. Dopiero wtedy warto rozważyć filtr nastrojów, i to jako nową regułę testowaną od zera.

## Zmiana zapisana 20.12.2026, przed pierwszymi danymi na żywo
Przedział ufności w `verdict.py` losuje całe dni, a nie pojedyncze transakcje, bo transakcje z jednego dnia są powiązane. Pomysł pochodzi z pliku `prawdopodobienstwo.py` użytkownika. Progi werdyktu (NIE / CZEKAJ / TAK) się nie zmieniają. Zmiana jest zapisana, zanim powstała pierwsza transakcja, więc nie jest dopasowaniem do wyników.

## Zmiana zapisana 23.12.2026: wielkość pozycji ograniczona gotówką (wybór użytkownika, wariant A)
Przy ryzyku 50 USD i ciasnym stopie bot kupował akcje średnio za ok. 73 000 USD dziennie na koncie 5 000 USD,
co bez dźwigni (prawdziwe akcje w XTB, bez CFD) jest niewykonalne. Od 24.12.2026 bot kupuje najwyżej tyle akcji,
na ile starcza wolnej gotówki z konta 5 000 USD (gotówka minus otwarte pozycje). Gdy gotówki brak, transakcja
jest zapisywana z 0 akcji i liczy się tylko do statystyki w R.
**Progi werdyktu się nie zmieniają:** średni wynik w R i porównanie z SPY liczone są dalej jak zapisano wyżej
(ryzyko 50 USD na transakcję). Werdykt pokazuje dodatkowo realny wynik konta w USD.
Transakcje są w USD; przewalutowanie z PLN dotyczy tylko wpłat i wypłat, więc kwoty w zł są wyłącznie informacją.

## Zapisane 23.12.2026: rezygnujemy z CFD i opcji
- **CFD:** według XTB 79% rachunków detalicznych traci na CFD; nasz ORB z dźwignią (dawna wielkość pozycji)
  stracił 39,6% konta w 61 sesjach. Nie używamy CFD w żadnej formie.
- **Opcje (XTB od 2.12.2026):** brak darmowej historii cen opcji, więc nie da się ich uczciwie przetestować;
  dźwignia i codzienna utrata wartości czasowej. Nie używamy.
- **Prowizja XTB:** 0% do 100 000 EUR obrotu miesięcznie, powyżej 0,2% (min. 10 EUR za zlecenie). Gra dzienna
  nawet na koncie 5 000 USD przekracza ten limit, co w teście dało −92,7% konta w 61 sesjach.
- Dodatkowa reguła do oceny na nowych danych: `ulepszenie_orb/POZNE_WEJSCIA.md`.

## Dodane 23.12.2026: dzienny limit straty −3R (tylko obserwacja)
Pomysł z ochron „StoplossGuard” i „MaxDrawdown” we Freqtrade: gdy straty z zamkniętych transakcji dnia sięgną
−3R, wiadomość KUP mówi, że na prawdziwym koncie trzeba skończyć na ten dzień. Papier dalej zapisuje transakcje
(oznaczone „po_limicie”), żeby statystyka była pełna, a werdykt pokazuje, jak wypadły transakcje po limicie.
Progi werdyktu się nie zmieniają. Limit −3R ustalony z góry, bez dopasowywania do danych.

## 23.12.2026: plan IKE/IKZE zostaje 25/35/40 w XTB (decyzja właściciela)
Po testach A1–A4 (ike_historia/WYNIKI.md) wybrana opcja 1: podział bez zmian. Świadomie przyjęte ryzyko: w złym
roku spadek może przekroczyć 10% (w testach do −13,1%). Ochrona: ostrzeżenia asystenta przy −5% i −10%.
Alternatywa na później: 20% akcji w XTB + 80% obligacji EDO (IKE-Obligacje lub IKZE-Obligacje), jedyny podział
w limicie 10% we wszystkich scenariuszach.

## 24.12.2026: poprawka liczb, na których oparto decyzję z 23.12 (podział bez zmian, decyzja należy do właściciela)
Test A1/A3 liczył na cenach miesięcznych zamiast dziennych (Yahoo przy „całej historii” podaje miesiące). Na cenach
dziennych spadki są większe: 25/35/40 od −10,0% do −16,9% (wcześniej −7,6% do −13,1%), 20 akcji / 80 EDO −6,3% w zł
i −11,4% bez pomocy złotego (wcześniej −4,1% i −8,8%). Wniosek: przy 25% akcji i obligacjach o zmiennej cenie limit
10% nie jest osiągalny; 20/80 z EDO nadal ma najmniejsze spadki. Podział zostaje 25/35/40, dopóki właściciel nie
zdecyduje inaczej.

## 24.12.2026: symulacja planu na 5 lat (ike_historia/symulacja.txt) – do decyzji przed 11.01.2027
500 zł miesięcznie przez 5 lat, 5 000 losowych ścieżek z prawdziwej historii od 2008 r.:

| Podział | Szansa spadku > 10% od szczytu | Konto kiedyś > 10% poniżej wpłat | Na koniec (mediana / zły 1 na 10) |
|---|---|---|---|
| 25/35/40, wariant najbliższy prawdy (TBSP bez waluty, XEON w euro) | 16% | 0% | 33 678 / 31 112 zł |
| 20 VWCE / 80 EDO | 0% | 0% | 35 170 / 33 609 zł |
| 25 VWCE / 75 EDO | 1% | 0% | 35 485 / 33 525 zł |

Wpłaty razem 30 000 zł. EDO założone na 5% rocznie (zależy od inflacji; wcześniejszy wykup kosztuje).
**Podział nie zmieniony** – decyzja należy do właściciela planu.

## 24.12.2026: reguła zakończenia bota ORB (ustalona z góry)
Jeśli werdykt miesięczny po co najmniej 60 sesjach z transakcjami brzmi **NIE** (cały przedział ufności wyniku po
kosztach poniżej zera), bot sam przestaje wysyłać pojedyncze sygnały KUP/SPRZEDAJ (status/orb_cisza.json). Papier
liczy dalej w tle (warianty w cieniu też), podsumowania i asystent IKE działają bez zmian. Włączyć z powrotem można
tylko nową decyzją zapisaną tutaj. Niezależnie od tego komenda /cisza włącza tryb cichy na życzenie.

## 24.12.2026: koszty i ograniczenia ważne dla wyboru podziału
- XTB pobiera 0,5% za przewalutowanie przy kupnie i sprzedaży ETF-ów w euro (tabela opłat z 20.10.2026). Przez 5 lat:
  25/35/40 (VWCE i XEON w euro) ok. 207 zł, 20 VWCE / 80 EDO ok. 64 zł.
- Obligacji EDO nie kupisz w XTB: na IKE tylko przez IKE-Obligacje w PKO BP. Jedna osoba może mieć **jedno IKE
  i jedno IKZE**. Wariant z EDO to np. IKE-Obligacje (EDO) + IKZE w XTB (VWCE).
- Symulacja z prawdziwą inflacją (ike_historia/symulacja2.txt): 25/35/40 – 18% szans na spadek > 10%, mediana
  33 463 zł; 20/80 EDO – 0%, mediana 34 890 zł; 30/70 EDO – 6%, mediana 35 466 zł.

## 24.12.2026: DECYZJA WŁAŚCICIELA – zostaje wariant A
Podział IKE 25% VWCE / 35% ETFBTBSP / 40% XEON, wszystko w XTB (PLAN_11_01.md, wariant A). Pierwsza wpłata 11.01.2027.
Asystent IKE bez zmian (był już tak ustawiony). Wariant z EDO odłożony.

## 24.12.2026: informacja do wariantu A – euro-gotówka (XEON) a polska inflacja
XEON przeliczony na złote wobec inflacji w Polsce (HICP, Eurostat): od 2008 r. realnie −1,5% rocznie, od 2016 r.
−3,2%, od 2021 r. −4,6%. Część 40% chroni przed spadkami, ale co roku traci siłę nabywczą. Dla porównania EDO z
założenia daje inflację + 2%. Informacja przy okazji analizy artykułu M. Iwucia (punkt 1); podział bez zmian –
decyzja właściciela.

## 25.12.2026: DECYZJA WŁAŚCICIELA – ETFBCASH zamiast XEON
Część bezpieczna 40%: Beta ETF Obligacji 6M (ETFBCASH, GPW, w złotych) zamiast XEON (euro-gotówka). Podział 25/35/40 bez zmian.
Powód (plan5/WYNIKI_LACZNE.md): w 172 oknach 5-letnich 2008–2026 przekroczenia limitu 10% brały się z kursu euro w XEON;
z gotówką w zł 0% okien ponad 10% (mediana 33 951 zł wobec 33 386 zł), także przy stopach o 1 pkt niższych. Przy okazji
mniej przewalutowania (tylko VWCE) i brak utraty siły nabywczej przez kurs euro. Minus: w ostrej panice (2008, 2020) euro
chroniło plan. Stopy NBP w symulacji przybliżone. Asystent IKE przestawiony (przypomnienia, /kupione CASH, /xtb CASH).
IKZE bez decyzji (zależy od stawki PIT i rozliczenia w Polsce).
