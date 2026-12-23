macska = {"név": "Cirmi", "kor": 3}

valasztas = input("Melyik adatot módosítod? (név/kor) ").strip().lower()

if valasztas in macska:
    print("Jelenlegi érték:", macska[valasztas])
    uj_ertek = input("Mire módosítsam? ")
    if valasztas == "kor":
        uj_ertek = int(uj_ertek)
    macska[valasztas] = uj_ertek
    print("Frissített adatok:", macska)
else:
    print("Nincs ilyen adat.")
