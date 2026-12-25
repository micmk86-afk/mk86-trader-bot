# Premiery samochodów: kup przed, sprzedaj po? (reguła zapisana 25.12.2026, przed liczeniem)
Lista 44 premier i pokazów (zdarzenia.json) ustalona przed liczeniem: Tesla 14, Ford 5, GM 4, Rivian, Lucid 3, NIO 4,
Ferrari 4, Volkswagen 3, Porsche, Toyota 2, Stellantis, Honda, XPeng. Daty z wiedzy ogólnej (możliwy błąd o 1 dzień).
Dzień 0 = pierwsza sesja w dniu premiery lub po nim (pokazy wieczorne: reakcja następnego dnia).
**Strategia główna:** kup na zamknięciu 20 sesji przed dniem 0, sprzedaj na zamknięciu 5 sesji po dniu 0.
Miara: zwrot akcji minus zwrot rynku w tym samym czasie (S&P 500 dla spółek z USA i ADR, DAX dla VOW3.DE i P911.DE),
po koszcie 1%. **Zaliczona**, gdy średnia nadwyżka > 0, dolna granica 95% przedziału (bootstrap po zdarzeniach) > 0
i dodatnia nadwyżka w ≥ 60% zdarzeń. Jedna próba.
Opisowo: osobno okres przed (−20 → 0) i po (0 → +5), osobno Tesla, oraz „sprzedaj plotkę, kup fakt”: kupno w dniu 0, sprzedaż po 20 sesjach.
