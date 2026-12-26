# Jak najszybciej odrobić straty po krachu (reguły zapisane 26.12.2026, przed liczeniem)
Dane: SPY i IEF (obligacje USA 7–10 lat), dziennie, skorygowane, 2002–2026 (bessy 2007–09, 2020, 2022); osobno w złotych: VWCE-proxy = ACWI×USD/PLN i IEF×USD/PLN (2008–2026).
Portfele: A 100% akcje; B 60/40 bez przywracania; C 60/40 z przywracaniem raz na kwartał; D 25/75 (jak IKE) z przywracaniem raz na kwartał; koszt 0,1% od obrotu.
**R1. Czas odrabiania:** dla każdej bessy akcji (szczyt → dno ≥ 20%) mierzę największy spadek portfela i liczbę sesji od szczytu portfela do powrotu na ten szczyt.
**R2. Premia z przywracania:** C a B – różnica wyniku od szczytu akcji do 2 lat po dnie. Zaliczone, gdy C > B we wszystkich 3 bessach.
**R3. Wpłaty w krachu:** 500 zł/USD co miesiąc od szczytu akcji: po ilu miesiącach wartość ≥ suma wpłat (A i D). Opis.
Przedziały niepewności: bootstrap blokowy (bloki 63 sesje, 2000 ścieżek) dla największego spadku A, C i D w całym okresie.

**R5 (dopisek 26.12.2026, 13:30 UTC, przed liczeniem). Schemat poza USA:** 25% akcji / 75% bezpiecznie, przywracanie raz na kwartał, dane miesięczne;
Japonia ^N225 od 1990 (bezpieczna część 1%/rok), Niemcy ^GDAXI od 1990 (3%/rok), GPW WIG (stopa referencyjna NBP z dane/stopy_nbp.json + 1 pkt; przed 1998 – 15%/rok).
Spadek i czas odrabiania liczone na wartości jednostki (bez wpływu wpłat). Porównanie ze 100% akcji. Zaliczony, gdy na wszystkich 3 rynkach
największy spadek ≤ połowy spadku 100% akcji ORAZ najdłuższy czas odrabiania krótszy.
