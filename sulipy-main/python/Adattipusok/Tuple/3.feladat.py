def szam_e(szoveg):
    szam = szoveg.removeprefix("-").replace(".", "", 1)
    return szam.isdecimal()


def pont_beker(nev):
    x = input(f"{nev} pont x koordinátája: ")
    y = input(f"{nev} pont y koordinátája: ")
    if szam_e(x) and szam_e(y):
        return (float(x), float(y))
    else:
        return None


def tavolsag(p, q):
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5


def kozelebbi(a, b):
    origo = (0, 0)
    a_tav = tavolsag(a, origo)
    b_tav = tavolsag(b, origo)
    if a_tav < b_tav:
        return "Az A pont van közelebb az origóhoz."
    elif b_tav < a_tav:
        return "A B pont van közelebb az origóhoz."
    else:
        return "Mindkét pont egyforma távol van az origótól."


a_pont = pont_beker("A")
b_pont = pont_beker("B")

if a_pont is not None and b_pont is not None:
    print(f"A két pont távolsága: {tavolsag(a_pont, b_pont):.3f}")
    print(kozelebbi(a_pont, b_pont))
else:
    print("Hiba: a koordináták csak számok lehetnek.")
