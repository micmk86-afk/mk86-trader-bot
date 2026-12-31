# Oceny materiałów od właściciela (31.12.2026). To nie jest porada inwestycyjna.

## 1. Aplikacja Neotaur: Copy Trade Anyone (NAVI WEALTH)
- **Kim są:** Navi Wealth (Pty) Ltd, RPA, licencja FSCA nr 55472; spółka zarejestrowana w 2025 r. (nr 2025/501730/07), dokumenty z 07.2026. Płatności obsługuje osobna spółka „Neotaur Global Limited”.
- **Co sprzedają:** CFD z dźwignią (akcje, waluty, krypto), „kopiowanie” innych traderów, „dożywotnia prowizja 0”, depozyt od 10 USD, „konto kredytowe” (bonusy).
- **Sygnały ostrzegawcze:** bardzo młoda firma; licencja z RPA (słaba ochrona dla klienta z Polski, brak zgody KNF na usługi w PL nieznany); reklamy na Facebooku z hasłami „2026 Premier Trading App” i „5000 rejestracji dziennie”; bonusy (w UE zakazane przy CFD dla klientów detalicznych); w opiniach Trustpilot i Google Play wpisy „100% scam”, problemy z wypłatą, „brak powiadomień o wejściu”. Są też pozytywne wpisy o udanej wypłacie.
- **Werdykt:** nie potwierdzam, że to oszustwo, ale ma wiele cech ryzykownego brokera offshore. „Prowizja 0” przy CFD znaczy, że zarabiają na spreadzie i na stratach klientów (większość klientów CFD traci). **Nie polecam wpłacać pieniędzy.** XTB (licencja KNF, IKE) jest bezpieczniejsze.
- **Czy bot może działać podobnie:** nie kopiujemy cudzych transakcji. Testy kopiowania (fundusze 13F, insiderzy) nie dały przewagi. Bot podaje sygnały „na niby” i karty dnia.

## 2. PDF-y „AI Analyzer Trading Knowledge Base” i specyfikacje 1.0–8.0
- Treść jest rozsądna i w większości zgodna z tym, co bot już robi: decyzja CZEKAJ bez przewagi, brak zmyślonych procentów, wynik Briera, testy krokowe (walk-forward), koszty, dziennik, którego nie da się zmienić, zapis reguły przed testem.
- **Wziąłem:** kartę dnia o 20:00 z decyzją (CZEKAJ / KUP / SPRZEDAJ) i polem „szansa: brak liczby”, dopóki nie ma kalibracji. PDF mówi wprost: `event_probability` ma być pusty bez kalibracji.
- **Uwaga:** PDF to instrukcja, nie „mózg”. Sam z siebie niczego nie uczy.

## 3. Wygląd jak „TRADING AI PRO” (EUR/USD KUPNO 68/22/10%, wejście, SL, TP)
- Format tak, liczby nie. Procenty 68/22/10 bez sprawdzenia na historii to zgadywanie podane jako pewność. Bot pokaże taką kartę z wejściem, SL i TP tylko dla strategii, która przejdzie test. Teraz żadna nie przeszła, więc karta mówi CZEKAJ.

## 4. Plik zip „day-trader-skill” (Jakeschincariol)
- Sprawdzony w pustym katalogu, nic nie uruchomiono. Licencja MIT, zwykły Python, publiczne dane (Yahoo, SEC, House Clerk). Nie znalazłem wysyłania danych na obce serwery ani ukrytego kodu. Zlecenia wymagają dwóch potwierdzeń, domyślnie handel na niby.
- **Nie instaluję** (zasada: żadnych obcych skilli). Pomysły ma podobne do naszych: symulacja 10 000 scenariuszy i kontrola ryzyka. Sam przyznaje, że „day trading większości ludzi przynosi straty”.

## 5. Kanał forexbee
- TubeAlfred ma 0 kredytów, więc materiał przeczytałem na stronie forexbee.co. Uczą formacji (inside bar, kliny, flagi, The Strat, strefy podaży i popytu) z celami i stopami, ale bez wyników testów.
- Nasze testy formacji (102 filmy YouTube, formacje, „formacje_dlugie”) nie dały przewagi po kosztach. Czytania wykresów uczy /szkola, czyli 30 lekcji wykresowych.

## 6. Dziesięć filmów (obejrzane po 4 klatki z każdego, bez dźwięku)
| film | co to | ocena |
|---|---|---|
| LuxAlgo „Opus 5.6 for trading” | reklama platformy, AI dobiera warianty strategii | marketing, brak wyników |
| Minecraft „fake news” | rozrywka | nie dotyczy |
| „Claude Trading” (Notalifish) | lista wielu małych zysków 1–3 USD | wybrane zrzuty, bez strat i bez kosztów, nie dowód |
| FCT insights (sponsorowane) | telefon z zyskami na złocie, robot | typowa reklama „bota”, wysokie ryzyko oszustwa |
| Flux Charts „BEST AI Buy/Sell” | wskaźnik TradingView, „skomentuj FC” | lejek sprzedażowy, strzałki rysowane po fakcie |
| XTB Research EUR/USD 2027 | artykuł analityczny | rzetelne źródło, ale to prognoza, nie sygnał |
| Tomek Lundgren (2 filmy) | rankingi strategii i krypto | opinie, bez testów |
| Banaszek.ai | Claude Code jako agent | narzędzie, nie strategia |
| Smart Risk „Smart Money Concepts” | wskaźnik FVG/strefy | testowaliśmy podobne: brak przewagi |
- **Prośby z filmów:** testy godzina/dzień/weekend/miesiąc/rok są zrobione w `horyzonty/WYNIKI.md`. ETF, CFD, opcje i akcje porównuje laboratorium: CFD −0,1%, kupno −1,6%, opcje −3,8% na transakcję. AI kontra Coca-Cola, Nestle i Nike też w `horyzonty/WYNIKI.md`. Stop loss na krach i zarabianie na krachu zbadały testy T1, P11 oraz K1–K7, bez przewagi.
- **„Nie przestawaj tradingu 24h” / „podawaj tylko sprawdzone wejścia”:** bot sprawdza rynek cały czas (krypto24, lab, paper), ale sprawdzone wejście musi przejść test. Gdy nic nie przechodzi, uczciwą odpowiedzią jest CZEKAJ. Teraz codziennie o 20:00 przychodzi karta dnia.

## 7. Książki i listy książek
- **Bogle** (kup cały rynek, koszty są pewne), **Housel** (czas, margines błędu, „wystarczająco”), **Iwuć „Finansowa forteca”** (najpierw rezerwa, potem IKE/IKZE): wszystkie trzy pasują do zamrożonego planu IKE. Dodane jako 8 nowych lekcji w /szkola (38 lekcji w cyklu).
- **Samołyk:** nie mam pewnej wiedzy o treści tej książki, więc nie wymyślam jej lekcji.
- Listy z portali (stockbroker, strefainwestorow, inwestomat, OBI 2024 i inne) polecają głównie te same pozycje: Bogle, Housel, Graham, Malkiel, Iwuć. Wniosek jest wspólny: tanio, szeroko, długo, bez zgadywania momentu.
- **Skill:** nie tworzę osobnego. Lekcje są w bocie, który już działa na Telegramie.

## 8. Tekst od Google AI (dywersyfikacja, ETF, DCA, stop loss, psychologia, dziennik, IKE/IKZE, demo)
- Poprawne podstawy. Prawie wszystko już mamy: plan 25/35/40, wpłaty co miesiąc, dziennik bota, gra na niby (/kup, /quiz, /live).
- Jedno zastrzeżenie: „stop loss chroni przed krachem” w naszych testach się nie potwierdził przy długim trzymaniu (T1, P11).

## 9. „/doctor prompt-audit CLAUDE.md”
- W tym repozytorium nie ma pliku CLAUDE.md, a takiej komendy nie ma wśród dostępnych narzędzi. Zasady pracy (polski, bez porad, IKE zamrożone) trzymam z rozmowy. Nic do naprawienia.
