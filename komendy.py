"""Komendy na Telegramie (D1) i alarm o przestoju bota (D2).

python3 komendy.py           odczytuje nowe wiadomości do bota i odpowiada na komendy z WŁASNEJ grupy:
                             /stan (papier ORB), /wynik (statystyki), /ike (portfel IKE/IKZE), /toppicks, /pomoc
python3 komendy.py --alarm   po sesji: ostrzega na grupie, gdy w dzień sesji bot ORB nic nie sprawdził
                             oraz gdy w zapisanej sesji brakuje świec (kontrola jakości danych)
python3 komendy.py --zapas   raz w miesiącu: test zapasowego kanału WhatsApp, wynik na Telegramie

Wiadomości z innych czatów są pomijane (bot odpowiada tylko na czat z TELEGRAM_CHAT_ID). Numer czatu ani token
nigdy nie trafiają do logów.
"""
import datetime as dt, json, os, sys, urllib.request

import notify

HERE = os.path.dirname(os.path.abspath(__file__))
OFFSET = os.path.join(HERE, "status", "telegram-offset.txt")
POMOC = ("<b>Komendy bota</b>\n/stan – papierowy ORB: podsumowanie\n/wynik – statystyki i wynik po kosztach\n"
         "/szanse – rachunek prawdopodobieństwa bota\n/rynki – rynki świata teraz\n/dziennik – plik CSV z transakcjami (Excel)\n"
         "/ike – portfel IKE/IKZE\n/toppicks – rekomendacje biur kontra WIG\n/dywidendy – kalendarz dywidend spółek z GPW\n/nastroje – komentarze StockTwits a kurs\n/katalizatory – decyzje banków centralnych w 30 dni\n/wiedza – jeden test i wniosek z rejestru\n/podzial 20 80 – symulacja dowolnego podziału IKE\n/cisza – mniej wiadomości (włącz/wyłącz)\n/cel 40000 – ile wpłacać, żeby dojść do celu\n/ikze – co dałoby IKZE (zwrot podatku) i haczyk\n/poduszka 3000 9000 – czy masz zapas poza IKE\n/spokojnie – mniej wiadomości (domyślnie włączone)\n/pierwsza – ściąga do pierwszej wpłaty krok po kroku\n/test – jak plan wypadłby w latach 2008–2026\n/szansa – szansa na zysk zależnie od czasu i sygnały dziś\n/kupione – potwierdź zakup (albo kwoty, np. VWCE 120@755,10)\n/kwota 300 – jednorazowo inna wpłata\n/historia – wpłaty i wartość do Excela\n/kryzys – Twój plan na spadki\n/straty – co naprawdę chroni pieniądze (wnioski z testów)\n/wykresy – odczyt wykresów 8 rynków i uczciwa szansa „wyżej za rok”\n/zgadnij – ćwiczenie: wykres bez końcówki, Ty zgadujesz (/gora, /dol)\n/oszustwo link lub opis – czy „bot” wygląda na naciąganie\n/szkola – lekcja dnia (pojęcie z giełdy z przykładem); /szkola 7 – wybrana\n/quiz – gra: pytanie o pojęcie z giełdy (/a /b /c /d)\n/plan – gra: stop i cel na prawdziwym wykresie z przeszłości (/a /b /c)\n/sprawdz NVDA – karta ryzyka przed zakupem\n/wiadomosci NVDA – zgłoszenia SEC i nagłówki: emisje, ostrzeżenia giełdy\n/sezon – kalendarz żywności w tym miesiącu + portfel sezonowy na niby\n/radar – przegląd ok. 150 rynków z XTB (AI, indeksy, surowce) i trend na niby\n/pozycja NVDA 100 – obserwuj pozycję (próg zera; tylko informacja)\n/kup NVDA 1000 – portfel na niby (/sprzedaj NVDA, /portfolio)\n/live – gra na żywo: wykres z ostatnich godzin, typ /wyzej albo /nizej za godzinę (bez pieniędzy)\n/kalendarz – terminy wpłat do telefonu\n/horyzont – plan na 10, 20 i 30 lat\n/xtb VWCE 0,16 … – porównaj stan z kontem XTB\n/etf – ranking tanich ETF-ów na świat\n/przerwa 3 – co kosztuje przerwa we wpłatach\n/emerytura 1986 – IKE do 60. urodzin\n\n<b>Handel i dyscyplina</b>\n/przed – lista przed transakcją\n/transakcja AAPL -1 kliknąłem – dziennik (w R)\n/dyscyplina – ocena tygodnia\n/dzwignia 5 – co robi dźwignia\n/koszty – ile XTB bierze za trzymanie CFD przez noc\n/seria – normalna seria strat\n/emocje – ile kosztuje panika\n/status – czy bot działa\n/wyniki – wszystkie testy na jednej stronie\n/kopia – prywatna kopia stanu IKE na ten czat\n/slepe – co już nie działa (ślepe uliczki)\n/pomysl … – dopisz pomysł do testu\n/urlop 14 – tylko ważne wiadomości przez 14 dni\n/menu – przyciski\n/pomoc – ta lista\n\n"
         "<b>Kolory</b>\n🟢 KUP / dobry dzień · 🔴 SPRZEDAJ / słaby dzień · 🟡 bez zmian\n🔵 cena · 🛑 stop-loss · 🎯 cel\n"
         "🩷 powód sprzedaży · 🟣 nastroje · 🟩/🟧 zysk/strata w historii\n✅ nic nie trzeba robić · 💰 dzień wpłaty IKE · "
         "⚠️/⛔ spadek portfela 5%/10%")


def updates(offset):
    token = os.environ["TELEGRAM_BOT_TOKEN"].strip()
    url = "https://api.telegram.org/bot%s/getUpdates?timeout=0&offset=%d&allowed_updates=%%5B%%22message%%22%%5D" % (token, offset)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.loads(r.read()).get("result", [])


def komenda(text):
    """'/stan@NazwaBota argumenty' -> 'stan'."""
    if not text or not text.startswith("/"):
        return None
    return text.split()[0][1:].split("@")[0].lower()


MENU = [["/ike", "/kupione", "/kryzys"], ["/szkola", "/quiz", "/live"], ["/portfolio", "/status", "/pomoc"]]

POMOC_KROTKA = ("<b>Najważniejsze komendy</b>\n\n"
                "<b>🏦 Mój plan</b>\n/ike – portfel IKE/IKZE\n/kupione – potwierdź wpłatę\n/kryzys – plan na spadki\n\n"
                "<b>🎓 Nauka i gry</b>\n/szkola – lekcja dnia\n/quiz – pytanie\n/live – zgadnij: wyżej czy niżej za godzinę\n"
                "/kup NVDA 1000 – portfel na niby (/portfolio, /sprzedaj NVDA)\n\n"
                "<b>🛡 Ryzyko</b>\n/sprawdz NVDA – karta ryzyka\n/wiadomosci NVDA – emisje, ostrzeżenia, nagłówki\n/przed – lista przed transakcją\n/oszustwo opis – czy to naciąganie\n\n"
                "<b>📊 Wyniki bota</b>\n/status – czy bot działa\n/wyniki – wszystkie testy\n/stan – papierowe wyniki\n/spokojnie – mniej/więcej wiadomości\n\n"
                "Pełna lista: /pomoc wszystko")

# 6.5: plain-language questions mapped to commands
PYTANIA = [(("przed transakcj", "czy kupić", "kliknąć", "kliknac"), "przed"), (("ile mam", "ike", "portfel", "konto", "oszczędności"), "ike"), (("orb", "bot", "sygnał", "wynik"), "stan"),
           (("rynek", "rynki", "giełda dziś"), "rynki"), (("ograniczyć strat", "nie tracić", "chronić", "ochron"), "straty"), (("kiedy zysk", "kiedy strat", "zgadnąć", "przewidzieć"), "szansa"), (("kryzys", "spad", "panik"), "kryzys"),
           (("wydarzen", "fed", "stopy"), "katalizatory"),
           (("lekcj", "szkoł", "szkola", "naucz mnie", "co to jest"), "szkola"),
           (("pomoc", "co umiesz", "komend"), "pomoc"), (("wyniki test", "wszystkie testy"), "wyniki")]


def z_pytania(text):
    t = (text or "").lower()
    for slowa, cmd in PYTANIA:
        if any(w in t for w in slowa):
            return cmd
    return None


def status_tekst():
    """7.1: when each part last ran (status files written by the workflows)."""
    L = ["🩺 <b>Stan bota</b>"]
    for nazwa, plik in (("ostatnie zadanie", "status/last-run.txt"), ("komendy", "status/telegram-offset.txt"),
                        ("tryb ciszy", "status/cisza.json"), ("koniec sygnałów ORB", "status/orb_cisza.json")):
        p = os.path.join(HERE, plik)
        if os.path.exists(p):
            kiedy = dt.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%d.%m %H:%M")
            L.append("• %s: %s" % (nazwa, kiedy))
        else:
            L.append("• %s: brak" % nazwa)
    L.append("Gdy zadanie na GitHubie się wysypie, dostaniesz osobny alarm ⚠️.")
    L.append("Koszt działania: 0 zł (publiczne repozytorium ma bez limitu minut GitHub Actions).")
    return "\n".join(L)


def odpowiedz(cmd, args=()):
    if cmd in ("przed", "dzwignia", "transakcja", "dyscyplina", "seria", "emocje"):
        import dyscyplina as d
        txt = {"przed": d.przed, "dyscyplina": d.zgodnosc, "seria": d.seria, "emocje": d.emocje}.get(cmd)
        notify.send(txt() if txt else (d.dzwignia(list(args)) if cmd == "dzwignia" else d.transakcja(list(args))), html=True)
        return True
    if cmd in ("xtb", "etf"):
        import ike
        notify.send(ike.porownaj_xtb(ike.wczytaj(), list(args)) if cmd == "xtb" else ike.ranking_etf(), html=True)
        return True
    if cmd in ("przerwa", "emerytura"):
        import importlib.util, ike
        spec = importlib.util.spec_from_file_location("sym2", os.path.join(HERE, "ike_historia", "symulacja2.py"))
        sym2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(sym2)
        c = ike.wczytaj()
        mapa = {"VWCE.DE": "VWCE", "ETFBTBSP.WA": "TBSP", "ETFBCASH.WA": "CASH", "XEON.DE": "XEON"}
        pdz = {mapa[k]: v for k, v in c["podzial"].items() if k in mapa} or None
        try:
            n = int(args[0]) if args else (3 if cmd == "przerwa" else 0)
        except ValueError:
            n = 0
        if cmd == "przerwa":
            notify.send(sym2.przerwa_tekst(max(1, min(n, 24)), pdz, c["kwota_zl"]), html=True)
        else:
            notify.send(sym2.emerytura_tekst(n, pdz, c["kwota_zl"]) if n > 1900 else
                        "🧓 Podaj rok urodzenia, np. <code>/emerytura 1986</code> (zostaje tylko w tej rozmowie).", html=True)
        return True
    if cmd in ("ikze", "poduszka"):
        import ike
        c = ike.wczytaj()
        notify.send(ike.ikze_tekst(c, args) if cmd == "ikze" else ike.poduszka_tekst(c, args), html=True)
        return True
    if cmd in ("zgadnij", "gora", "góra", "dol", "dół"):
        import cwiczenie
        if cmd == "zgadnij":
            notify.telegram_file(cwiczenie.nowe(), "📊 <b>Ćwiczenie z wykresu</b>: w górę czy w dół przez 20 sesji? Odpowiedz /gora albo /dol.")
        else:
            notify.send(cwiczenie.odpowiedz(cmd in ("gora", "góra")), html=True)
        return True
    if cmd in ("kup", "sprzedaj", "portfolio", "portfel"):
        import portfel
        notify.send(portfel.kup(list(args)) if cmd == "kup" else portfel.sprzedaj(list(args)) if cmd == "sprzedaj"
                    else portfel.portfolio(), html=True)
        return True
    if cmd in ("radar", "ai"):
        import radar
        notify.send(radar.tekst(radar.wczytaj()), html=True)
        return True
    if cmd in ("sezon", "zywnosc", "żywność"):
        import sezon_zywnosc
        notify.send(sezon_zywnosc.tekst(), html=True)
        return True
    if cmd in ("wiadomosci", "wiadomości", "news"):
        import wiadomosci
        try:
            notify.send(wiadomosci.analiza(args[0]) if args else "Napisz np.: /wiadomosci SNDK", html=True)
        except Exception as e:
            notify.send("📰 Nie udało się pobrać wiadomości (%s). Spróbuj za chwilę." % type(e).__name__)
        return True
    if cmd in ("pozycja", "sprawdz", "sprawdź"):
        import ochrona
        if cmd == "pozycja":
            notify.send(ochrona.komenda_pozycja(list(args)), html=True)
        else:
            notify.send(ochrona.karta(args[0]) if args else "Napisz np.: /sprawdz NVDA", html=True)
        return True
    if cmd in ("live", "nazywo", "teraz", "wyzej", "wyżej", "nizej", "niżej"):
        import gry
        if cmd in ("live", "nazywo", "teraz"):
            plik, podpis = gry.live()
            notify.telegram_file(plik, podpis)
        else:
            notify.send(gry.typ_live(cmd in ("wyzej", "wyżej")), html=True)
        return True
    if cmd in ("quiz", "plan", "a", "b", "c", "d"):
        import gry
        if cmd == "quiz":
            notify.send(gry.quiz(), html=True)
        elif cmd == "plan":
            plik, podpis = gry.plan()
            notify.telegram_file(plik, podpis)
        else:
            notify.send(gry.odpowiedz(cmd), html=True)
        return True
    if cmd in ("szkola", "szkoła", "lekcja"):
        import szkola
        nr = int(args[0]) if args and str(args[0]).isdigit() else None
        notify.send(szkola.lekcja(nr=nr), html=True)
        return True
    if cmd in ("oszustwo", "oszustwa", "scam"):
        import oszustwa
        notify.send(oszustwa.ocena(" ".join(args)), html=True)
        return True
    if cmd == "wykresy":
        import odczyt_wykresow as wykresy
        dane = {}
        for sym, _ in wykresy.RYNKI:
            try:
                dane[sym] = wykresy.pobierz(sym)
            except Exception:
                pass
        notify.send(wykresy.tekst(wykresy.odczyt(dane)), html=True)
        return True
    if cmd == "straty":
        import straty
        notify.send(straty.tekst(), html=True)
        return True
    if cmd == "szansa":
        import importlib.util
        spec = importlib.util.spec_from_file_location("szansa_test", os.path.join(HERE, "szansa", "test.py"))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        notify.send(m.tekst(), html=True)
        return True
    if cmd == "test":
        sys.path.insert(0, os.path.join(HERE, "plan_test"))
        import raport
        notify.send(raport.tekst(), html=True)
        return True
    if cmd == "spokojnie":
        import paper
        on = not paper.spokojnie()
        os.makedirs(os.path.dirname(paper.SPOKOJNIE), exist_ok=True)
        json.dump({"wlaczone": on}, open(paper.SPOKOJNIE, "w"))
        notify.send("🧘 Tryb spokojny %s. %s" % ("włączony" if on else "wyłączony",
                    "Dostajesz tylko to, co ważne: IKE, alarmy, werdykty, zmiany kosztów XTB, piątkowe podsumowanie i "
                    "poniedziałkowy skrót." if on else "Wracają pojedyncze sygnały, codzienne podsumowania i skróty."))
        return True
    if cmd == "pierwsza":
        import ike; notify.send(ike.sciaga_pierwsza(), html=True)
        return True
    if cmd == "koszty":
        import importlib.util
        spec = importlib.util.spec_from_file_location("xtb_koszty", os.path.join(HERE, "xtb", "koszty.py"))
        k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
        notify.send(k.tekst_raportu(json.load(open(k.PLIK))) if os.path.exists(k.PLIK)
                    else "🌙 Tabela kosztów XTB jeszcze nie pobrana.", html=True)
        return True
    if cmd == "kopia":
        import prywatne
        if not prywatne.wyslij_kopie():
            notify.send("🔐 Na razie nie ma czego kopiować (brak wpłat i wpisów w dzienniku).")
        return True
    if cmd in ("slepe", "pomysl"):
        import rejestr
        if cmd == "slepe":
            notify.send(rejestr.slepe() + "\n\n" + rejestr.prog(), html=True)
        else:
            plik = os.path.join(HERE, "status", "kolejka.json")
            k = json.load(open(plik)) if os.path.exists(plik) else []
            opis = " ".join(args)[:300]
            if opis:
                k.append({"data": dt.date.today().isoformat(), "pomysl": opis})
                os.makedirs(os.path.dirname(plik), exist_ok=True)
                json.dump(k, open(plik, "w"), ensure_ascii=False, indent=1)
            notify.send("💡 Zapisane do kolejki testów (%d czeka). Zamienię to w regułę przed liczeniem." % len(k) if opis
                        else "💡 Napisz pomysł, np. <code>/pomysl kupno po trzech spadkowych dniach</code>", html=True)
        return True
    if cmd == "urlop":
        import paper
        try:
            dni = int(args[0]) if args else 14
        except ValueError:
            dni = 14
        os.makedirs(os.path.dirname(paper.URLOP), exist_ok=True)
        do = (dt.date.today() + dt.timedelta(days=dni)).isoformat() if dni > 0 else None
        json.dump({"do": do}, open(paper.URLOP, "w"))
        notify.send("🏖 Tryb urlopu do %s: bez sygnałów i porannego skrótu; IKE, alarmy spadków i awarie dalej przychodzą."
                    % dt.date.fromisoformat(do).strftime("%d.%m") if do else "🏁 Koniec urlopu: wszystko wraca.", html=True)
        return True
    if cmd == "menu":
        notify.send("📱 Przyciski są pod polem wpisywania.", html=True, przyciski=MENU)
        return True
    if cmd == "status":
        notify.send(status_tekst(), html=True)
        return True
    if cmd in ("kwota", "historia"):
        import ike
        c = ike.wczytaj()
        if cmd == "kwota":
            notify.send(ike.ustaw_kwote(c, list(args)), html=True)
        else:
            plik = os.path.join(HERE, "status", "ike_historia.csv")
            os.makedirs(os.path.dirname(plik), exist_ok=True)
            open(plik, "w", encoding="utf-8-sig").write(ike.historia_csv(c))
            notify.telegram_file(plik, "📄 Historia IKE: wpłaty i wartość dzień po dniu (otwórz w Excelu).", kind="document")
        return True
    if cmd in ("kupione", "kryzys", "kalendarz"):
        import ike
        c = ike.wczytaj()
        if cmd == "kupione":
            notify.send(ike.potwierdz_zakup(c, list(args)), html=True)
        elif cmd == "kryzys":
            notify.send("\n".join(["🧯 <b>Twój plan na kryzys</b> (przypomnę go przy spadku o 5%, 7% i 10%):", ""] +
                                   ["• " + x for x in c["plan_kryzysowy"]] + ["", ike.CZEKAJ_KRACH, "", ike.KRACH_TESTY]), html=True)
        else:
            rok = max(dt.date.today().year, int(c.get("start", "2027")[:4]))
            plik = os.path.join(HERE, "status", "wplaty_%d.ics" % rok)
            os.makedirs(os.path.dirname(plik), exist_ok=True)
            open(plik, "w", newline="").write(ike.kalendarz_ics(c, rok))
            notify.telegram_file(plik, "📅 Terminy wpłat IKE na %d. Otwórz plik w telefonie, żeby dodać je do kalendarza "
                                       "(z przypomnieniem o 9:00)." % rok, kind="document")
        return True
    if cmd == "horyzont":
        import importlib.util, ike
        spec = importlib.util.spec_from_file_location("sym2", os.path.join(HERE, "ike_historia", "symulacja2.py"))
        sym2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(sym2)
        c = ike.wczytaj()
        mapa = {"VWCE.DE": "VWCE", "ETFBTBSP.WA": "TBSP", "ETFBCASH.WA": "CASH", "XEON.DE": "XEON"}
        notify.send(sym2.horyzont_tekst({mapa[k]: v for k, v in c["podzial"].items() if k in mapa} or None,
                                        kwota=c["kwota_zl"]), html=True)
        return True
    if cmd in ("podzial", "cel"):
        import importlib.util
        spec = importlib.util.spec_from_file_location("sym2", os.path.join(HERE, "ike_historia", "symulacja2.py"))
        sym2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(sym2)
        if cmd == "podzial":
            notify.send(sym2.podzial_tekst(list(args)), html=True)
        else:
            import ike
            c = ike.wczytaj()
            mapa = {"VWCE.DE": "VWCE", "ETFBTBSP.WA": "TBSP", "ETFBCASH.WA": "CASH", "XEON.DE": "XEON"}
            w = {mapa[k]: v for k, v in c["podzial"].items() if k in mapa} or None
            notify.send(sym2.cel_tekst(list(args), podzial=w, kwota=c["kwota_zl"]), html=True)
        return True
    if cmd == "cisza":   # quiet mode: no single buy/sell messages, the evening summary still lists them
        import paper
        try:
            on = not json.load(open(paper.CISZA)).get("wlaczone")
        except Exception:
            on = True
        os.makedirs(os.path.dirname(paper.CISZA), exist_ok=True)
        json.dump({"wlaczone": on}, open(paper.CISZA, "w"))
        notify.send("🔕 Tryb cichy włączony: bez pojedynczych sygnałów KUP/SPRZEDAJ, wszystko w wieczornym podsumowaniu. "
                    "Alarmy i IKE bez zmian. /cisza wyłącza." if on else
                    "🔔 Tryb cichy wyłączony: sygnały KUP/SPRZEDAJ znowu od razu.", html=True)
        return True
    if cmd == "wyniki":
        notify.send(wyniki_tekst(), html=True)
        return True
    if cmd in ("pomoc", "start", "help"):
        pelna = bool(args) and args[0].lower() in ("wszystko", "all", "więcej", "wiecej")
        notify.send(POMOC if pelna else POMOC_KROTKA, html=True, przyciski=None if pelna else MENU)
    elif cmd == "stan":
        import paper; paper.summary()
    elif cmd == "wynik":
        import paper; paper.statystyki()
    elif cmd == "szanse":
        import paper; paper.szanse()
    elif cmd == "wiedza":
        import raport_wiedzy
        notify.send(raport_wiedzy.tekst(), html=True)
    elif cmd == "katalizatory":
        sys.path.insert(0, os.path.join(HERE, "katalizatory")); import katalizatory
        notify.send("\n".join(katalizatory.tydzien(dni=30)), html=True)
    elif cmd == "nastroje":
        sys.path.insert(0, os.path.join(HERE, "nastroje")); import analiza_nastrojow; notify.send(analiza_nastrojow.raport(), html=True)
    elif cmd == "dywidendy":
        import dywidendy; notify.send(dywidendy.main(), html=True)
    elif cmd == "rynki":
        import rynki; notify.send(rynki.panel(), html=True)
    elif cmd == "dziennik":
        import subprocess; subprocess.run([sys.executable, os.path.join(HERE, "kopia.py"), "--wyslij"], check=False)
    elif cmd == "ike":
        import ike; ike.stan()
    elif cmd == "toppicks":
        sys.path.insert(0, os.path.join(HERE, "top_picks"))
        import sledz
        t = sledz.tekst(sledz.wyniki())
        notify.send(t or "„Top Picks 2027”: wynik będzie po pierwszej sesji 2027 roku.", html=bool(t))
    else:
        return False
    return True


def jutro_tekst(dzis):
    """One line about tomorrow for the quiet-day note."""
    import ike
    j = dzis + dt.timedelta(days=1)
    c = ike.wczytaj()
    L = []
    if ike.czy_dzien_wplaty(c, j):
        L.append("💰 dzień wpłaty IKE (plan zakupu rano)")
    elif not ike.roboczy(j):
        L.append("giełdy zamknięte")
    if j.weekday() == 0:
        L.append("poranny skrót tygodnia")
    if j.weekday() == 4:
        L.append("piątkowe podsumowanie tygodnia")
    return ", ".join(L) or "zwykły dzień, wiadomość tylko jeśli coś ważnego"


WIECZOR = os.path.join(HERE, "status", "wieczor.txt")


SKRZYNKA = os.path.join(HERE, "status", "do_wyslania.txt")


def skrzynka():
    """One-off outbox: a message committed to status/do_wyslania.txt (Telegram HTML) is sent once, then the file is removed."""
    if not os.path.exists(SKRZYNKA):
        return False
    tekst = open(SKRZYNKA, encoding="utf-8").read().strip()
    if tekst:
        notify.send(tekst[:4000], html=True)
    os.remove(SKRZYNKA)
    return bool(tekst)


KARTY = os.path.join(HERE, "status", "karty.json")      # journal of evening cards (decision + S&P 500 close)
P5 = os.path.join(HERE, "status", "p5_niby.json")        # P5 volatility target, paper only, monthly
KOSZT_TR = __import__("koszty").RUNDA_CFD_USD           # round trip at XTB (koszty.py), as in the lab


def _wykres(pobierz, sym, rng="5d"):
    import ochrona
    return (pobierz or (lambda s, r="5d": ochrona.yahoo(s, r, "1d")))(sym, rng)


def _zamkniecia(pobierz, sym, rng="5d"):
    return [x for x in _wykres(pobierz, sym, rng)["indicators"]["quote"][0]["close"] if x]


def rynki_dnia(pobierz=None):
    """One line: today's move of S&P 500, bitcoin and gold (Yahoo), or '' when there is no data."""
    L = []
    for sym, nazwa in (("SPY", "S&P 500"), ("BTC-USD", "bitcoin"), ("GLD", "złoto")):
        try:
            z = _zamkniecia(pobierz, sym)
            L.append("%s %+.1f%%" % (nazwa, 100 * (z[-1] / z[-2] - 1)))
        except Exception:
            pass
    return ", ".join(L)


def _wczytaj(sciezka, domyslnie):
    try:
        return json.load(open(sciezka, encoding="utf-8"))
    except (OSError, ValueError):
        return domyslnie


def _zapisz(sciezka, dane):
    os.makedirs(os.path.dirname(sciezka), exist_ok=True)
    json.dump(dane, open(sciezka, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


MIESIACE = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień", "październik", "listopad", "grudzień"]


def rozlicz_karty(karty, miesiac):
    """5: how the CZEKAJ decisions of a month looked: would buying S&P 500 for one day (cost 1.73%) have lost?"""
    k = [x for x in karty if x["data"][:7] == miesiac and x.get("spy")]
    wyn = [b["spy"] / a["spy"] - 1 - KOSZT_TR for a, b in zip(k, k[1:]) if a["decyzja"] == "CZEKAJ" and b["spy"] != a["spy"]]
    if not wyn:
        return ""
    strat = sum(w < 0 for w in wyn)
    return ("📒 <b>Rozliczenie kart: %s</b> – %d decyzji CZEKAJ. Kupno S&P 500 na 1 dzień straciłoby po kosztach %d z %d razy "
            "(średnio %+.1f%%). %s" % (MIESIACE[int(miesiac[5:]) - 1], len(wyn), strat, len(wyn), 100 * sum(wyn) / len(wyn),
                                         "CZEKAJ się obroniło." if strat * 2 > len(wyn) else "Tym razem CZEKAJ kosztowało okazje."))


def p5_miesiac(dzis, pobierz=None):
    """4: P5 (share of stocks = 15% / 20-day volatility, max 100%) on S&P 500, paper only, rebalanced monthly.
    Returns a report line on the first card of a new month, else ''. Cash earns 0% (simplification, says so)."""
    st = _wczytaj(P5, {})
    mies = dzis.strftime("%Y-%m")
    if st.get("miesiac") == mies:
        return ""
    import dane_kontrola
    wyk = _wykres(pobierz, "SPY", "3mo")
    problemy = dane_kontrola.z_wykresu(wyk, "etf")
    if problemy:   # wrong data must not move the paper result; the month is retried on the next card
        return "🧪 P5 na niby: pominięte w tym miesiącu – błędne dane S&P 500 (%s)." % problemy[0]
    z = [x for x in wyk["indicators"]["quote"][0]["close"] if x]
    r = [b / a - 1 for a, b in zip(z[-21:], z[-20:])]
    zm = (sum((x - sum(r) / len(r)) ** 2 for x in r) / (len(r) - 1)) ** 0.5 * 252 ** 0.5
    udzial = min(1.0, 0.15 / zm) if zm else 1.0
    cena = z[-1]
    linia = ""
    if st:
        zw = cena / st["cena"] - 1
        st["p5"] *= 1 + st["udzial"] * zw; st["spy"] *= 1 + zw
        for k in ("p5", "spy"):
            st["szczyt_" + k] = max(st["szczyt_" + k], st[k]); st["spadek_" + k] = min(st["spadek_" + k], st[k] / st["szczyt_" + k] - 1)
        linia = ("🧪 <b>P5 na niby</b> (od %s, 10 000 zł): %s zł, największy spadek %.0f%% · samo S&P 500: %s zł, spadek %.0f%%. "
                 "Udział akcji na ten miesiąc: %.0f%% (gotówka bez odsetek). Tylko obserwacja, IKE bez zmian." % (
                     st["start"], format(round(st["p5"]), ",").replace(",", " "), 100 * st["spadek_p5"],
                     format(round(st["spy"]), ",").replace(",", " "), 100 * st["spadek_spy"], 100 * udzial))
    else:
        st = {"start": dzis.isoformat(), "p5": 10000.0, "spy": 10000.0, "szczyt_p5": 10000.0, "szczyt_spy": 10000.0,
              "spadek_p5": 0.0, "spadek_spy": 0.0}
        linia = "🧪 <b>P5 na niby</b> startuje dziś: udział akcji %.0f%% (zmienność %.0f%% rocznie). Raport co miesiąc." % (100 * udzial, 100 * zm)
    st.update(miesiac=mies, cena=cena, udzial=udzial)
    _zapisz(P5, st)
    return linia


def ike_niepotwierdzone(dzis):
    """2: on the deposit day, a reminder in the evening card if the purchase is not confirmed yet."""
    try:
        import ike
        op = ike.wczytaj()["stan"].get("ostatni_plan") or {}
    except Exception:
        return ""
    if op.get("miesiac") == dzis.strftime("%Y-%m") and not op.get("kupione"):
        return "💰 Dziś był plan zakupu IKE. Kupione? Odpisz /kupione (albo inne kwoty: /kupione VWCE 120 TBSP 180 CASH 200)."
    return ""


def wieczor(teraz=None, pobierz=None):
    """Every evening after 20:00 (Warsaw), once: a short day card in the signal format, always with a decision.
    Without a tested edge the decision is CZEKAJ, and there is no made-up probability (AI Analyzer rule: uncalibrated -> none).
    Also: journal of cards, monthly accounting, P5 paper report, IKE purchase reminder. Sent from komendy and wieczor workflows."""
    from zoneinfo import ZoneInfo
    import glob
    teraz = teraz or dt.datetime.now(ZoneInfo("Europe/Warsaw"))
    dzis = teraz.date().isoformat()
    if teraz.hour < 20 or (os.path.exists(WIECZOR) and open(WIECZOR).read().strip() == dzis):
        return False
    byly = any(open(f).read().strip() == dzis for f in glob.glob(os.path.join(HERE, "status", "wyslane-*.txt"))
               if not f.endswith(("wyslane-komendy.txt", "wyslane-wieczor.txt")))
    os.makedirs(os.path.dirname(WIECZOR), exist_ok=True)
    open(WIECZOR, "w").write(dzis)
    rynki = rynki_dnia(pobierz)
    karty = _wczytaj(KARTY, [])
    try:
        spy = _zamkniecia(pobierz, "SPY")[-1]
    except Exception:
        spy = None
    extra = []
    if karty and karty[-1]["data"][:7] != dzis[:7]:
        extra.append(rozlicz_karty(karty, karty[-1]["data"][:7]))
    try:
        extra.append(p5_miesiac(teraz.date(), pobierz))
    except Exception:
        pass
    try:
        import prognozy
        if prognozy.dodaj_miesieczne(teraz.date()):
            extra.append("🔮 Zapisane 4 prognozy na ten miesiąc (z samej historii); rozliczenie po końcu miesiąca w /wyniki.")
    except Exception:
        pass
    karty = [x for x in karty if x["data"] != dzis] + [{"data": dzis, "decyzja": "CZEKAJ", "spy": spy}]
    _zapisz(KARTY, karty[-400:])
    notify.send("\n".join(x for x in [
        "🌙 <b>Karta dnia %s</b>" % teraz.strftime("%d.%m"),
        "📈 Rynki dziś: %s" % rynki if rynki else "",
        "⏸ <b>Decyzja: CZEKAJ</b> – dziś żadna strategia nie ma sprawdzonej przewagi po kosztach.",
        "🎯 Szansa: brak liczby – nie zgaduję procentów bez sprawdzenia na historii.",
        "📨 %s" % ("Inne wiadomości bota poszły dziś osobno." if byly else "Dziś cisza: nic ważnego się nie działo."),
        ike_niepotwierdzone(teraz.date()),
        "✅ Bot działa. Jutro: %s." % jutro_tekst(teraz.date()),
        "IKE: bez zmian, plan 25/35/40."] + extra if x), html=True)
    return True


def wyniki_tekst():
    """3: one page of all registered tests (rejestr.json)."""
    r = _wczytaj(os.path.join(HERE, "rejestr.json"), [])
    tak = [x for x in r if str(x.get("wynik", "")).startswith(("tak", "częściowo", "tylko"))]
    nie = [x for x in r if str(x.get("wynik", "")).startswith("nie")]
    L = ["📊 <b>Wszystkie testy: %d badań, %d wariantów</b>" % (len(r), sum(int(x.get("prob", 1)) for x in r)),
         "❌ bez przewagi: %d · ✅/🟡 coś przeszło: %d · opisowe: %d" % (len(nie), len(tak), len(r) - len(nie) - len(tak)), "",
         "<b>Co przeszło (choć częściowo):</b>"]
    L += ["• %s – %s" % (x["co"][:70], str(x["wynik"])[:90]) for x in tak[-8:]]
    L += ["", "<b>Najnowsze:</b>"] + ["• %s %s – %s" % (x["data"][5:], x["co"][:60], str(x["wynik"])[:60]) for x in r[-3:]]
    try:
        import prognozy
        L += ["", prognozy.tekst()]
    except Exception:
        pass
    L += ["", "<i>Uwaga: testy na spółkach, które przetrwały do dziś, zawyżają wyniki – danych o bankrutach prawie nie ma.</i>"]
    L += ["", "<i>Wniosek z całości: krótki handel przegrywa z kosztami; działa tanie, szerokie i długie trzymanie (plan IKE).</i>"]
    return "\n".join(L)


def obsluz():
    chat = os.environ["TELEGRAM_CHAT_ID"].strip()
    off = int(open(OFFSET).read().strip() or 0) if os.path.exists(OFFSET) else 0
    n = 0
    seen = set()
    for u in updates(off):
        off = max(off, u["update_id"] + 1)
        m = u.get("message") or {}
        if str(m.get("chat", {}).get("id")) != chat:   # someone else's chat: ignore silently
            continue
        if m.get("document") and (m.get("caption") or "").strip().lower().startswith("/przywroc"):
            import prywatne
            try:
                ok = prywatne.przywroc(m["document"]["file_id"])
                notify.send("🔐 Przywrócone: %s." % (", ".join(ok) or "nic (to nie jest kopia bota)"))
            except Exception as e:
                notify.send("🔐 Nie udało się przywrócić kopii (%s)." % type(e).__name__)
            n += 1
            continue
        if (dt.datetime.now().timestamp() - m.get("date", 0)) > 6 * 3600:   # stale (bot was off): skip
            continue
        cmd = komenda(m.get("text")) or z_pytania(m.get("text"))
        klucz = (m.get("text") or "").strip().lower() if cmd in ("podzial", "cel", "pozycja", "sprawdz", "wiadomosci", "kup", "sprzedaj", "kupione", "kwota", "transakcja", "xtb",
                                                                 "dzwignia", "przerwa", "emerytura", "pomysl", "poduszka", "ikze") else cmd
        if cmd and klucz not in seen and odpowiedz(cmd, (m.get("text") or "").split()[1:]):   # repeats answer once
            seen.add(klucz); n += 1
    os.makedirs(os.path.dirname(OFFSET), exist_ok=True)
    open(OFFSET, "w").write(str(off))
    try:
        import ochrona
        for w in ochrona.sprawdz_pozycje():
            notify.send(w, html=True)
    except Exception as e:
        print("ochrona: %s" % type(e).__name__)
    try:
        import gry
        for w in gry.rozlicz_live():
            notify.send(w, html=True)
    except Exception as e:
        print("gra live: %s" % type(e).__name__)
    try:
        skrzynka()
    except Exception as e:
        print("skrzynka: %s" % type(e).__name__)
    try:
        wieczor()
    except Exception as e:
        print("wieczór: %s" % type(e).__name__)
    try:
        import prywatne; prywatne.kopia_tygodniowa()
    except Exception as e:
        print("kopia: %s" % type(e).__name__)
    print("komendy: odpowiedzi %d" % n)


def alarm(today=None):
    """D2: a session day (data-5m holds today's file) on which the ORB bot checked nothing."""
    today = today or dt.date.today()
    if not os.path.exists(os.path.join(HERE, "data-5m", "%s.csv.gz" % today)):
        print("alarm: dziś nie było sesji (brak pliku data-5m)"); return False
    led = json.load(open(os.path.join(HERE, "paper", "ledger.json")))
    done = led["orb"]["done"]
    dates = set(done.values()) if isinstance(done, dict) else set()
    if str(today) in dates:
        print("alarm: bot działał"); return False
    notify.send("⚠️ <b>Bot ORB dziś nie działał</b> (%s): sesja w USA była, a bot nie sprawdził żadnej spółki. "
                "Sprawdzę przyczynę; zapytaj mnie w czacie." % today.strftime("%d.%m.%Y"), html=True)
    return True


def jakosc(today=None):
    """Data quality: a saved session where many stocks miss candles (78 on a normal day, 42 on a half day)."""
    import csv, gzip, collections
    sys.path.insert(0, HERE)
    import harmonogram_czas
    today = today or dt.date.today()
    f = os.path.join(HERE, "data-5m", "%s.csv.gz" % today)
    if not os.path.exists(f):
        return None
    n = collections.Counter(r["symbol"] for r in csv.DictReader(gzip.open(f, "rt")))
    full = 42 if today in harmonogram_czas.WCZESNIEJSZE_ZAMKNIECIE else 78
    tickers = [l.strip() for l in open(os.path.join(HERE, "tickers.txt")) if l.strip() and not l.startswith("#")]
    short = [s for s, k in n.items() if k < 0.9 * full]
    missing = len(tickers) - len(set(tickers) & set(n))
    bad = len(short) > 0.1 * max(1, len(n)) or missing > 0.1 * max(1, len(tickers))
    print("jakość danych %s: spółek %d, z brakami świec %d, brak spółek %d" % (today, len(n), len(short), missing))
    if bad:
        notify.send("⚠️ <b>Dane z sesji %s są niepełne</b>: %d spółek z brakami świec, %d spółek bez danych. "
                    "Statystyki z tego dnia mogą być mniej dokładne." % (today.strftime("%d.%m.%Y"), len(short), missing),
                    html=True)
    return bad


def zapas():
    """Monthly check of the WhatsApp fallback; the result goes to Telegram."""
    text = "Test kanału zapasowego bota (raz w miesiącu). Jeśli to widzisz na WhatsAppie, wszystko działa."
    ok = []
    for name, fn in (("CallMeBot", notify.whatsapp_callmebot), ("WhatsApp Cloud", notify.whatsapp_cloud)):
        try:
            fn(text); ok.append("✅ %s działa" % name)
        except RuntimeError as e:
            ok.append(("⚪ %s nie jest ustawiony" if "not set" in str(e) else "❌ %s: błąd") % name)
    if all(x.startswith("⚪") for x in ok):   # nothing set up yet (planned for January): stay quiet
        print("kanał zapasowy: jeszcze nieustawiony, bez wiadomości")
        return
    notify.send("🔧 <b>Test kanału zapasowego (WhatsApp)</b>\n" + "\n".join(ok) +
                "\n<i>Gdy Telegram nie działa, bot wysyła wiadomości tym kanałem.</i>", html=True)


def przypomnienie(today=None):
    """One-off reminder on 31 Jan 2027: the main test of the project and the WhatsApp fallback."""
    today = today or dt.date.today()
    if today != dt.date(2027, 1, 31):
        print("przypomnienie: nie dziś"); return False
    notify.send("⏰ <b>Przypomnienie: koniec stycznia</b>\n"
                "• Główny test projektu: werdykt bota ORB był 28.01 – sprawdźmy go razem\n"
                "• Ustawienie zapasowego kanału WhatsApp\n"
                "Napisz do mnie w czacie, a zaczniemy.", html=True)
    return True


if __name__ == "__main__":
    if "--alarm" in sys.argv:
        alarm(); jakosc()
    elif "--przypomnienie" in sys.argv:
        przypomnienie()
    elif "--zapas" in sys.argv:
        zapas()
    else:
        obsluz()
