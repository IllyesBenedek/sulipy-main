nyelvek_szotar = []
nyelvek_lista = []
fajlnev = "Timeline_of_programming_languages.txt"

with open(fajlnev, encoding="utf-8") as fajl:
    fajl.readline()
    fajl.readline()
    for sor in fajl:
        adatok = sor.strip().split(";")
        if len(adatok) == 4 and adatok[0].isdigit():
            ev = int(adatok[0])
            nyelv = adatok[1].strip()
            keresztnev = adatok[2].strip()
            vezeteknev = adatok[3].strip()
            szotar = {"ev": ev, "nyelv": nyelv}
            szotar["keresztnev"] = keresztnev
            szotar["vezeteknev"] = vezeteknev
            nyelvek_szotar.append(szotar)
            nyelvek_lista.append([ev, nyelv, keresztnev, vezeteknev])
        else:
            print("Hibás sor:", sor.strip())

print(nyelvek_szotar)
print(nyelvek_lista)
