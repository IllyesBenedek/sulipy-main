piros = input("Piros (0-255): ")
zold = input("Zöld (0-255): ")
kek = input("Kék (0-255): ")

if piros.isdecimal() and zold.isdecimal() and kek.isdecimal():
    szin = {"piros": int(piros), "zöld": int(zold), "kék": int(kek)}
    legtobb = max(szin.values())
    legkevesebb = min(szin.values())
    if legtobb <= 255:
        if szin["zöld"] > 0:
            print("Van benne zöld.")
        else:
            print("Nincs benne zöld.")
        for nev, ertek in szin.items():
            if ertek == legtobb:
                print("Legtöbb:", nev)
            if ertek == legkevesebb:
                print("Legkevesebb:", nev)
    else:
        print("Hiba: a szám legfeljebb 255 lehet.")
else:
    print("Hiba: csak nemnegatív egész számot adj meg.")
