import random

gepi = set()
tippek = set()

while len(gepi) < 5:
    gepi.add(random.randint(0, 10))

while len(tippek) < 5:
    bemenet = input("Adj meg egy számot (0-10): ").strip()
    if not bemenet.isdecimal():
        print("Hiba: csak 0 és 10 közötti egész számot írj be!")
    elif int(bemenet) > 10:
        print("Hiba: a szám 0 és 10 között legyen!")
    elif int(bemenet) in tippek:
        print("Ezt a számot már megadtad!")
    else:
        tippek.add(int(bemenet))

talalt = gepi & tippek
nem_talalt = tippek - gepi
rogzitett = gepi | tippek
kimaradt = set(range(11)) - rogzitett

print("A gép számai:", sorted(gepi))
print("A te számaid:", sorted(tippek))
print("Eltalált:", len(talalt), "db:", sorted(talalt))
print("Nem talált tipp:", len(nem_talalt), "db:", sorted(nem_talalt))
print("Ki nem talált gépi számok:", sorted(gepi - tippek))
print("Rögzített számok:", sorted(rogzitett))
print("Egyikben sem szerepelt:", sorted(kimaradt))
