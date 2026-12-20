from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timedelta

@dataclass(frozen=True)
class Swieca:
    start: datetime
    open: float
    high: float
    low: float
    close: float

@dataclass(frozen=True)
class Transakcja:
    wejscie: float
    stop: float
    cel: float
    wyjscie: float
    r: float
    powod: str

def _zamknij(wejscie, stop, cel, wyjscie, r, powod):
    return Transakcja(wejscie, stop, cel, wyjscie, r, powod)

def backtest_dnia(swiece, minuty_swiecy, minuty_zakresu=15, cel_r=2.0, poslizg=0.0, sciezka="stop_pierwszy"):
    if minuty_swiecy <= 0 or minuty_zakresu <= 0:
        raise ValueError("długość świecy i zakresu musi być dodatnia")
    if sciezka not in {"stop_pierwszy", "cel_pierwszy"}:
        raise ValueError("nieznana ścieżka świecy")
    if not swiece:
        return None
    uporzadkowane = sorted(swiece, key=lambda s: s.start)
    otwarcie = uporzadkowane[0].start
    koniec_zakresu = otwarcie + timedelta(minutes=minuty_zakresu)
    krok = timedelta(minutes=minuty_swiecy)
    zakres = [s for s in uporzadkowane if s.start + krok <= koniec_zakresu]
    if len(zakres) * minuty_swiecy < minuty_zakresu:
        return None
    gora = max(s.high for s in zakres); dol = min(s.low for s in zakres); srodek = (gora + dol) / 2.0
    po_zakresie = [s for s in uporzadkowane if s.start >= koniec_zakresu]
    wejscie = stop = cel = ryzyko = None
    for swieca in po_zakresie:
        if wejscie is None:
            if swieca.high < gora:
                continue
            planowane = max(swieca.open, gora)
            wejscie = planowane + poslizg
            stop = srodek - poslizg
            if wejscie <= stop:
                return None
            ryzyko = wejscie - stop
            cel = wejscie + cel_r * ryzyko
        trafia_stop = swieca.low <= stop
        trafia_cel = swieca.high >= cel
        if trafia_stop and trafia_cel:
            if sciezka == "stop_pierwszy":
                return _zamknij(wejscie, stop, cel, stop, -1.0, "stop_i_cel_liczony_jako_stop")
            return _zamknij(wejscie, stop, cel, cel, cel_r, "stop_i_cel_liczony_jako_cel")
        if trafia_stop:
            return _zamknij(wejscie, stop, cel, stop, -1.0, "stop")
        if trafia_cel:
            return _zamknij(wejscie, stop, cel, cel, cel_r, "cel")
    if wejscie is None:
        return None
    wyjscie = po_zakresie[-1].close - poslizg
    return _zamknij(wejscie, stop, cel, wyjscie, (wyjscie - wejscie) / ryzyko, "koniec_sesji")
