import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lab
def r(i, w, p="X", typ="opcja"):
    return {"pomysl": p, "typ": typ, "od": "2027-01-%02d %02d:00" % (1 + i // 24, i % 24), "wynik_proc": w}
zle = [r(i, -1 - (i % 3) * 0.1) for i in range(40)]                     # clearly losing: retired after 30
dobre = [r(i, 0.5 + (i % 3) * 0.1, p="Y") for i in range(40)]
male = [r(i, -1 + (i % 2) * 1.9, p="Z") for i in range(40)]              # noisy around zero: stays
akt, wyl = lab.wylaczenia(zle + dobre + male)
assert list(wyl) == ["X | opcja"] and sum(x["pomysl"] == "X" for x in akt) == 30
assert sum(x["pomysl"] == "Y" for x in akt) == 40 and sum(x["pomysl"] == "Z" for x in akt) == 40
akt, wyl = lab.wylaczenia([r(i, -1) for i in range(20)])                # fewer than 30: nothing retired
assert wyl == {} and len(akt) == 20
print("test_lab_wylaczenia: OK")
