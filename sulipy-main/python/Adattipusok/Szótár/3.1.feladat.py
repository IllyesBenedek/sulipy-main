konyv = {"cím": "Egri csillagok", "oldalszám": 500, "kölcsönözhető": True}
print("Jelenlegi adatok:", konyv)

uj_kulcs = input("Mi legyen az új kulcs? ").strip().lower()

if uj_kulcs in konyv:
    print("Ilyen kulcs már van.")
else:
    uj_ertek = input("Mi legyen az értéke? ")
    konyv[uj_kulcs] = uj_ertek
    print("Frissített adatok:", konyv)
