konyvek = []

while True:
    szerzo = input("Szerző (ENTER = vége): ").strip()
    if szerzo == "":
        break

    cim = input("Cím: ").strip()
    if cim == "":
        print("A cím nem lehet üres, a könyv nem került mentésre.")
    else:
        konyv = {"szerző": szerzo, "cím": cim}
        konyvek.append(konyv)

if konyvek:
    print("A rögzített könyvek:")
    for konyv in konyvek:
        print(f"{konyv['szerző']}: {konyv['cím']}")
else:
    print("Nem rögzítettél egy könyvet sem.")
