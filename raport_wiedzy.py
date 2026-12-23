"""Comiesięczny raport wiedzy (pomysł 10): jeden test z rejestru, jeden wniosek, prostym językiem.
Kolejne miesiące biorą kolejne testy (rotacja po numerze miesiąca). python3 raport_wiedzy.py [--druk]"""
import datetime as dt, sys

import notify, rejestr


def tekst(dzis=None, r=None):
    dzis = dzis or dt.date.today()
    r = r or rejestr.wczytaj()
    z = [x for x in r if x.get("wniosek")]
    x = z[(dzis.year * 12 + dzis.month) % len(z)]
    return ("🎓 <b>Raport wiedzy – %s</b>\n\n🔬 Test: %s (%s)\n📌 Wynik: %s\n💡 Wniosek: %s\n\n%s" % (
        dzis.strftime("%m.%Y"), x["co"], x["data"], x["wynik"], x["wniosek"], rejestr.tekst(r)))


if __name__ == "__main__":
    t = tekst()
    print(t) if "--druk" in sys.argv else notify.send(t, html=True)
