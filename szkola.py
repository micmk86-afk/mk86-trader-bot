"""Szkoła dnia: one short market concept each morning, explained plainly, with an example from real data
or from this project's own tests. Rotates by date; /szkola shows today's lesson, /szkola 5 a chosen one."""
import datetime as dt

LEKCJE = [
    ("Świeca", "Jedna świeca to podsumowanie okresu: korpus = otwarcie→zamknięcie, knoty = najwyższa i najniższa cena.",
     "BTC 25.12.2026: mały korpus (niezdecydowanie) po serii spadków – rynek się waha, ale to jeszcze nie sygnał."),
    ("Trend", "Trend wzrostowy = coraz wyższe szczyty i dołki; spadkowy = coraz niższe. Najprościej: cena wobec średnich 50 i 200 dni.",
     "Grudzień 2026: wszystkie 10 badanych kryptowalut w trendzie spadkowym (cena < średnia 50 < średnia 200)."),
    ("Średnia krocząca", "Średnia z ostatnich N dni wygładza szum. Średnia 200 dni to „długi trend”, 50 dni – „średni”.",
     "BTC: średnia 50 dni ≈ 56,6 tys. USD, 200 dni ≈ 68,4 tys., cena ≈ 49,9 tys. – cena pod obiema."),
    ("Wsparcie i opór", "Wsparcie to „podłoga”, gdzie cena wcześniej odbijała; opór to „sufit”. Służą głównie do ustawiania stopu.",
     "BTC: wsparcie ok. 42,5 tys., opór ok. 81 tys. USD (dołki i szczyty z 90 dni)."),
    ("Wolumen", "Ile akcji/monet zmieniło właściciela. Ruch przy dużym wolumenie ma większą wagę niż przy pustym rynku.",
     "Największy wolumen BTC w ostatnich 120 dniach był w dniu ostrego spadku na początku grudnia – panika sprzedających."),
    ("RSI", "Wskaźnik 0–100: poniżej 30 rynek mocno wyprzedany, powyżej 70 mocno wykupiony. To nie jest sygnał kupna/sprzedaży sam w sobie.",
     "Nasz test F1 (RSI(5)<20) na 30 rynkach: przewaga nad losowym wejściem zbyt słaba po korekcie (p=0,049 przy progu 0,0083)."),
    ("Spread i koszty", "Spread to różnica między ceną kupna a sprzedaży. Każda transakcja kosztuje – pewna strata na start.",
     "Krypto24 na historii: −0,19% na transakcję, głównie przez koszty częstego handlu (tysiące transakcji)."),
    ("Przewalutowanie", "Kupując akcje w USD/EUR z konta w PLN płacisz za wymianę waluty – przy kupnie i przy sprzedaży.",
     "Lab: 7 transakcji kupna w USD średnio −2,02%; bez przewalutowania byłoby −1,02% – połowę straty zjadał kantor."),
    ("Stop-loss", "Zlecenie, które sprzedaje przy ustalonej stracie. Chroni przed katastrofą, ale w panice wyrzuca z rynku tuż przed odbiciem.",
     "Test P11: stop −15% po kupnie w krachu kosztował 13–45 pkt proc. w 3 lata względem trzymania."),
    ("Wielkość pozycji", "Ile ryzykujesz na jedną transakcję. Zasada 1–2% kapitału pozwala przetrwać serię strat.",
     "Przy 1% ryzyka 10 strat z rzędu to −9,6% kapitału; przy 10% ryzyka – −65%."),
    ("R (jednostka ryzyka)", "1R = kwota, którą tracisz, gdy zadziała stop. Wynik liczy się w R, a nie w złotówkach – łatwiej porównać.",
     "Transakcja z ryzykiem 50 zł zamknięta na +100 zł = +2R. Dziennik bota (/transakcja) liczy właśnie w R."),
    ("Seria strat", "Nawet dobra metoda ma serie strat. Przy 50% trafień 5–7 strat z rzędu w 100 transakcjach to normalność.",
     "Bot sam włącza przerwę 24 h po 3 stratach z rzędu – żeby emocje nie przejęły sterów."),
    ("Dźwignia", "Pożyczone pieniądze brokera: dźwignia 1:10 mnoży zysk i stratę 10 razy. Spadek o 10% = utrata całego wkładu.",
     "Dlatego w IKE/IKZE nie ma dźwigni ani CFD – tylko ETF-y kupione za własne pieniądze."),
    ("ETF", "Fundusz notowany na giełdzie, który kupuje cały koszyk (np. kilka tysięcy spółek z całego świata). Jeden zakup = szerokie rozproszenie.",
     "VWCE w Twoim planie IKE to akcje z całego świata w jednym instrumencie, koszt ok. 0,2% rocznie."),
    ("Rozproszenie", "Nie wszystko w jednym miejscu. Różne spółki, kraje i aktywa spadają w różnym czasie i z różną siłą.",
     "2022: WIG20TR −38%, akcje zagraniczne liczone w PLN tylko −9% (test krach_pl)."),
    ("Obsunięcie (drawdown)", "Spadek od szczytu do dołka. Mówi, ile bólu trzeba wytrzymać, zanim wróci szczyt.",
     "WIG w 2008: −62%. Schemat 25% akcji / 75% bezpieczne: obsunięcie ok. 16% zamiast 70% (test R5)."),
    ("Czas w rynku", "Im dłużej trzymasz szeroki rynek, tym większa szansa na plus. Krótko to prawie rzut monetą.",
     "Akcje/indeksy: wyżej po 1 dniu w 54% przypadków, po roku w 80% (dane 10 lat, 6 rynków)."),
    ("Kupowanie w krachu", "Po dużym spadku przyszłe wyniki bywały lepsze, ale nikt nie zna dna – dalszy spadek jest częsty.",
     "Test P10: po spadku −50% indeksy często spadały jeszcze dalej; trzymanie 3 lat i tak wygrywało ze stopem."),
    ("Gotówka „na okazję”", "Kuszące: trzymać pieniądze i czekać na krach. W praktyce rynek częściej rośnie, niż spada.",
     "Test P7: czekanie z gotówką na spadek dało mniej niż regularne wpłaty na S&P, WIG i Nikkei."),
    ("Regularne wpłaty (DCA)", "Stała kwota co miesiąc bez zgadywania. Kupujesz więcej, gdy tanio, mniej, gdy drogo.",
     "Twój plan: 500 zł miesięcznie przez 5 lat – bez prób trafiania w dołki."),
    ("Backtest", "Sprawdzenie metody na danych z przeszłości. Musi być uczciwy: bez zaglądania w przyszłość, z kosztami.",
     "Twój bot 1.6 w uczciwym backteście 2006–2026: lepszy od losowych wejść, ale gorszy od kupienia i trzymania."),
    ("Przeuczenie (overfitting)", "Metoda idealnie dopasowana do przeszłości, która nie działa w przyszłości. Najczęstsza pułapka.",
     "Dlatego dzielimy dane: ustawienia wybieramy na 2010–2017, oceniamy dopiero na 2018–2026."),
    ("Losowy bliźniak", "Porównanie metody z losowymi wejściami o tej samej liczbie i długości. Jeśli nie bije losu – to szczęście.",
     "Breakout(100) z filmów bił losowego bliźniaka tylko na 7 z 30 rynków – czyli nie działa."),
    ("Dziennik transakcji", "Zapis: co, dlaczego, jaki wynik, co czułeś. Po miesiącu widać własne błędy czarno na białym.",
     "/transakcja w bocie zapisuje wynik w R; w piątek dostajesz ocenę zgodności z zasadami."),
    ("Emocje: FOMO i panika", "Strach przed przegapieniem każe kupować na szczycie; panika – sprzedawać w dołku.",
     "Z filmów: prawdziwe eksperymenty z pieniędzmi traciły głównie przez nerwowe decyzje i opcje (WSJ −30%)."),
    ("Oszustwa „botów”", "Gwarantowany zysk, arbitraż, „wpłać na smart contract”, memecoiny, wyłączone komentarze = czerwone flagi.",
     "14 z ~100 przeanalizowanych filmów miało cechy oszustwa. /oszustwo sprawdza opis lub link."),
    ("Dywidenda", "Część zysku spółki wypłacana akcjonariuszom. Wysoka stopa dywidendy nie oznacza dobrej inwestycji.",
     "Test: top-5 dywidendowych spółek GPW dało 3,1% rocznie wobec 15,3% przy równym podziale."),
    ("Obligacje", "Pożyczasz pieniądze państwu lub firmie za odsetki. Krótkie obligacje są spokojne, długie potrafią mocno spaść.",
     "Długie polskie obligacje traciły w 2008 i 2022 – dlatego w planie są ETF-y na krótkie obligacje i gotówkę."),
    ("Inflacja", "Spadek wartości pieniądza. Gotówka bez odsetek co roku traci siłę nabywczą.",
     "Przy inflacji 4% rocznie 10 000 zł po 10 latach kupi tyle, co dziś ok. 6 760 zł."),
    ("Prognoza a pewność", "Nikt nie zna przyszłości. Uczciwa prognoza to szansa w %, a nie „na pewno wzrośnie”.",
     "Nasz model prognoz: 0 z 30 par rynek/okres z przewagą po korekcie – najbliżej EUR/PLN na 1 dzień."),
    # Lessons from books (Bogle, Housel, Iwuć) checked against our own tests
    ("Bogle: kup cały rynek", "„Nie szukaj igły w stogu siana – kup cały stóg”. Fundusz indeksowy ma cały rynek, więc nie musisz zgadywać zwycięzców.",
     "W naszych testach ponad 40 strategii wyboru spółek i momentów nie pobiło zwykłego trzymania szerokiego ETF-u po kosztach."),
    ("Bogle: koszty są pewne", "Zysk rynku jest niepewny, koszty są pewne. Każdy procent opłat co roku odbiera część procentu składanego.",
     "Koszt 1,73% za transakcję: kupno na dzień traciło średnio −1,7%, na rok zarabiało (test horyzontów 31.12)."),
    ("Housel: czas to składnik", "Procent składany potrzebuje lat i tego, żeby nie wyjść w złym momencie.",
     "S&P 500: szansa na plus po dniu 54%, po roku 82%, po 5 latach 85% (test krachu K4)."),
    ("Housel: margines błędu", "Plan ma przetrwać rzeczy, których się nie spodziewasz. Margines bezpieczeństwa jest ważniejszy niż maksymalny zysk.",
     "Plan IKE ma 75% w obligacjach i gotówce, żeby spadek całości nie przekroczył ok. 10%."),
    ("Housel: wystarczająco", "Największe straty biorą się z chęci „więcej”. Wiedz, ile ci wystarczy, i nie ryzykuj tego, co już masz.",
     "Dźwignia CFD i opcje w naszym laboratorium: średnio −0,1% i −3,8% na transakcję po kosztach."),
    ("Iwuć: najpierw poduszka", "Forteca finansowa zaczyna się od rezerwy na 3–6 miesięcy wydatków, a dopiero potem inwestycje.",
     "Komenda /poduszka 3000 9000 liczy, na ile miesięcy starczy twoja rezerwa."),
    ("Iwuć: IKE i IKZE to tarcza", "Konta IKE i IKZE chronią zysk przed podatkiem Belki (19%) – przy długim oszczędzaniu to duża różnica.",
     "Dlatego plan 500 zł miesięcznie jest w IKE w XTB, a nie na zwykłym rachunku."),
    ("Horyzont a koszty", "Im krócej trzymasz, tym większą część ruchu zjadają koszty. Godzina i dzień prawie zawsze przegrywają.",
     "Test 31.12: na plus po kosztach 0–8% transakcji godzinnych i dziennych na SPY, QQQ i złocie."),
]


def lekcja(dzien=None, nr=None):
    i = (nr - 1) % len(LEKCJE) if nr else (dzien or dt.date.today()).toordinal() % len(LEKCJE)
    t, opis, prz = LEKCJE[i]
    return "🎓 <b>Szkoła dnia %d/%d: %s</b>\n%s\n<i>Przykład:</i> %s" % (i + 1, len(LEKCJE), t, opis, prz)


def krotko(dzien=None):
    """One line for the morning brief."""
    i = (dzien or dt.date.today()).toordinal() % len(LEKCJE)
    t, opis, _ = LEKCJE[i]
    return "🎓 Szkoła dnia: <b>%s</b> – %s (więcej: /szkola)" % (t, opis)
