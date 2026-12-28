'''
Az adatok beolvasása fájlból,
egy-egy sor az 'adatok' nevű lista egy-egy eleme
'''
adatok = []
with open('autok_listaja.txt', 'r', encoding='utf-8') as fajl:
    for sor in fajl:
        # strip() metódus eltávolítja a sorvégi \n-t
        adatok.append(sor.strip())


'''
A 'autok' nevű lista 'auto' nevű szótár típusokat fog tartalmazni,
egy autó adatait egy szótár tárolja
'''
auto = {}  # egy auto adatai
autok = []  # szótárakat tartalmazó lista
for elem in adatok:
    auto_adatai = elem.split()
    auto['rendszam'] = auto_adatai[0]
    auto['marka'] = auto_adatai[1]
    auto['tipus'] = auto_adatai[2]
    auto['kor'] = int(auto_adatai[3])
    if auto_adatai[4] == '1':
        auto['javitva'] = True
    else:
        auto['javitva'] = False
    auto['koltseg'] = int(auto_adatai[5])

    autok.append(auto)
    auto = {}  # egy új, üres szótár objektum deklarálása ugyanazon a néven

print(autok)

print("------------- 1. feladat -------------")
legoregebb = autok[0]
for auto in autok:
    if auto['kor'] > legoregebb['kor']:
        legoregebb = auto
print(f"A legöregebb autó: {legoregebb['rendszam']}, "
      f"{legoregebb['marka']} {legoregebb['tipus']}, "
      f"{legoregebb['kor']} éves.")

print("------------- 2. feladat -------------")
print("A már megjavított autók rendszáma:")
for auto in autok:
    if auto['javitva']:
        print(auto['rendszam'])

print("------------- 3. feladat -------------")
osszeg = 0
for auto in autok:
    osszeg += auto['koltseg']
atlag = osszeg / len(autok)
print(f"Az egy autóra jutó átlagos javítási költség: {atlag:.0f} Ft.")

print("------------- 4. feladat -------------")
rendszam = input("Adjon meg egy rendszámot (pl. ABC-123)! ").strip().upper()
bent_van = False
for auto in autok:
    if auto['rendszam'] == rendszam:
        bent_van = True
if bent_van:
    print("A megadott rendszámú autó a műhelyben van.")
else:
    print("A megadott rendszámú autó nincs a műhelyben.")

print("------------- 5. feladat -------------")
betu = input("Adjon meg egy betűt! ").strip().lower()
if len(betu) == 1 and betu.isalpha():
    talalatok = []
    for auto in autok:
        if betu in auto['marka'].lower() or betu in auto['tipus'].lower():
            talalatok.append(f"{auto['marka']} {auto['tipus']}")
    if talalatok:
        print("A megadott betű az alábbi autók márka- vagy "
              "típusmegnevezésében fordul elő:")
        for nev in talalatok:
            print(nev)
    else:
        print("Nincs ilyen betűt tartalmazó autó a műhelyben.")
else:
    print("Hibás bemenet: pontosan egy betűt adjon meg!")
