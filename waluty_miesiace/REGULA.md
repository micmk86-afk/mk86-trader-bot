# Czy kursy walut mają „swoje” miesiące? (reguła zapisana 25.12.2026, przed liczeniem)
Dane: średnie kursy NBP (tabela A, api.nbp.pl) EUR/PLN i USD/PLN od 2002, koniec każdego miesiąca.
Test: dla każdej pary i każdego miesiąca kalendarzowego średnia zmiana kursu w tym miesiącu; 24 testy, korekta Bonferroniego
(trzeba |t| > 3,1). Sprawdzenie stabilności: lata 2002–2013 a 2014–2026 (ten sam znak w obu połowach).
Zarobek: strategia „kup walutę przed miesiącem, który średnio rośnie (wyliczonym tylko z lat wcześniejszych), sprzedaj po nim”,
koszt wymiany 0,5% w każdą stronę (jak w XTB). Zaliczony, gdy po kosztach średnio > 0 i t > 2.
