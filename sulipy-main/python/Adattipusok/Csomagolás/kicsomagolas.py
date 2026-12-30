# tuple kicsomagolás
pont = (5, -7)
x, y = pont
print(f'{x=}, {y=}')
print()

# lista kicsomagolása
jelentkezo = ['Kiss Péter', 29, 'szoftverfejlesztő']
nev, kor, foglalkozas = jelentkezo
print(f'{nev=}, {kor=}, {foglalkozas=}')
print()

# szótár kicsomagolása
adatok = {'osztály': '10.A', 'létszám': 23}
kulcs_1, kulcs_2 = adatok
print(f'{kulcs_1=}, {kulcs_2=}')

osztaly, letszam = adatok.values()
print(f'{osztaly}, {letszam}')
print()
