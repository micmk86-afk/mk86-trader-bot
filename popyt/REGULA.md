# Popyt w Google Trends a kurs akcji (reguła zapisana 25.12.2026, przed liczeniem)
Pomysł użytkownika: „jeśli ludzie czegoś szukają i tego chcą, to może wzrosnąć”.
Dane: Google Trends przez Firecrawl (firecrawl-trends, interest_over_time, „all”, miesięcznie od 2004), osobne zapytanie
dla każdej spółki. USA (świat): Tesla, Netflix, Nvidia, Microsoft, Intel, AMD, Boeing, Nike, Starbucks, McDonald's,
Disney, Pfizer, Coca-Cola, Ford, Walmart, Amazon, Costco, Adobe. Polska (geo PL): CD Projekt, Orlen, PKO BP, KGHM,
Dino, CCC, LPP, Allegro, XTB, PZU, Budimex, Pekao.
**Nietypowy popyt** = log(wartość w miesiącu) − log(średnia z 12 poprzednich miesięcy).
Co miesiąc: kup trzecią część spółek z najwyższym nietypowym popytem, sprzedaj na krótko trzecią część z najniższym
(osobno nie łączymy USA i PL: ranking w każdej grupie, wynik średni z obu). Wynik: zwrot w następnym miesiącu
(górna trzecia minus dolna trzecia), koszt 0,2% miesięcznie. Lata 2006–2025.
**Zaliczony**, gdy średnia > 0, dolna granica 95% (bootstrap po miesiącach) > 0 i średnia > 0 osobno w 2006–2015 i 2016–2025.
Jedna próba. Opis: sama górna trzecia wobec średniej spółki.
