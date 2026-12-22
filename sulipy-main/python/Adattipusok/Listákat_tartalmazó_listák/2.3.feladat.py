def racs_kiir(racs):
    for sor in racs:
        for elem in sor:
            print(elem, end="")
        print()


tarolo = [[" O ", " O ", " O "],
          [" O ", " O ", " O "],
          [" O ", " O ", " O "]]

x = int(input("Add meg az oszlop koordinátát (0-2):"))
y = int(input("Add meg a sor koordinátát (0-2):"))

while 0 <= x <= 2 and 0 <= y <= 2:
    tarolo[y][x] = " + "
    racs_kiir(tarolo)
    x = int(input("Add meg az oszlop koordinátát (0-2): "))
    y = int(input("Add meg a sor koordinátát (0-2): "))
