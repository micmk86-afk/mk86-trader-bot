import sys, unittest
from datetime import datetime
sys.path.insert(0, ".")
from orb_silnik import Swieca, backtest_dnia
def _swieca(h, m, o, hi, lo, c): return Swieca(datetime(2026, 12, 21, h, m), o, hi, lo, c)
class TestOrb(unittest.TestCase):
    def _dzien(self):
        return [_swieca(9,30,100,101,99,100.5), _swieca(9,35,100.5,102,100,101), _swieca(9,40,101,101.5,100.5,101),
                _swieca(9,45,101,103,100.8,102.5), _swieca(9,50,102.5,102.6,100.4,100.6)]
    def test_stop_na_kolejnej_swiecy(self):
        t = backtest_dnia(self._dzien(), 5); self.assertEqual(t.powod, "stop"); self.assertAlmostEqual(t.wejscie, 102); self.assertAlmostEqual(t.stop, 100.5); self.assertAlmostEqual(t.r, -1)
    def test_ta_sama_swieca_liczy_stop_a_nie_cel(self):
        s = self._dzien(); s[4] = _swieca(9,50,102.5,110,100.4,109)
        self.assertAlmostEqual(backtest_dnia(s,5,sciezka="stop_pierwszy").r, -1); self.assertAlmostEqual(backtest_dnia(s,5,sciezka="cel_pierwszy").r, 2)
    def test_swieca_zakresu_nie_otwiera_pozycji(self):
        s = [_swieca(9,30,100,101,99,100), _swieca(9,35,100,130,99,129), _swieca(9,40,129,129.5,128,129), _swieca(9,45,129,129.2,128.5,129)]
        self.assertIsNone(backtest_dnia(s, 5))
    def test_luka_wchodzi_po_otwarciu(self):
        s = self._dzien(); s[3] = _swieca(9,45,104,104.2,103.5,104); s[4] = _swieca(9,50,104,104.1,103.8,104)
        t = backtest_dnia(s, 5); self.assertAlmostEqual(t.wejscie, 104); self.assertEqual(t.powod, "koniec_sesji")
    def test_cel(self):
        s = self._dzien(); s[4] = _swieca(9,50,102.5,106,102,105.5); t = backtest_dnia(s, 5); self.assertEqual(t.powod, "cel"); self.assertAlmostEqual(t.r, 2)
if __name__ == "__main__": unittest.main()
