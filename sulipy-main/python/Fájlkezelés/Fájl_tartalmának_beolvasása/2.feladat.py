betuk = 0
maganhangzok_szama = 0
szavak = 0
maganhangzok = "aáeéiíoóöőuúüű"

with open("parduc.txt", encoding="utf-8") as fajl:
    szoveg = fajl.read()

for karakter in szoveg:
    if karakter.isalpha():
        betuk += 1
        if karakter.lower() in maganhangzok:
            maganhangzok_szama += 1

for szo in szoveg.split():
    if szo.strip("-–.,:;!?") != "":
        szavak += 1

print("Betűk száma:", betuk)
print("Magánhangzók száma:", maganhangzok_szama)
print("Szavak száma:", szavak)
