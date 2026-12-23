konyv = {"cím": "Egri csillagok", "oldalszám": 500, "kölcsönözhető": True}
print("Jelenlegi adatok:", konyv)

valasz = "igen"

while valasz == "igen":
    uj_kulcs = input("Mi legyen az új kulcs? ").strip().lower()

    if uj_kulcs == "":
        print("A kulcs nem lehet üres.")
    elif uj_kulcs in konyv:
        print("Ilyen kulcs már van.")
    else:
        konyv[uj_kulcs] = input("Mi legyen az értéke? ")

    valasz = input("Bővíted még? (igen/nem) ").strip().lower()

print("Frissített adatok:", konyv)
