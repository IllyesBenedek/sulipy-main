adatok = []
with open("diak_adatok.txt", "r", encoding="UTF-8") as fajl:
    for sor in fajl:
        adatok.append(sor.strip())

print(adatok)
diak = {}
diakok = []
for elem in adatok:
    diak_adatok = elem.split()
    diak["vezeteknev"] = diak_adatok[0]
    diak["keresztnev"] = diak_adatok[1]
    diak["eletkor"] = int(diak_adatok[2])
    diak["osztaly"] = (diak_adatok[3])
    if diak_adatok[4] == "1":
        diak["kollegista"] = True
    else:
        diak["kollegista"] = False
    diakok.append(diak)
    diak = {}

print(diakok)


"""
1.feladat
10.A osztályos tanulók neveinek kiírása
"""
print("\n----------> 1.feladat >----------")
print("10.A osztályos diákok:")
for diak in diakok:
    if diak["osztaly"] == "10.A":
        print(diak["vezeteknev"] + " " + diak["keresztnev"])


"""
2.feladat
10.B osztályos tanulók kigyüjtése listába
"""
print("\n----------> 2.feladat <----------")
# listák leképezése: lásd sulipy.hu 6.4 fejezetében
print("10.B osztályos diákok listában")
osztaly_10B = [diak for diak in diakok if diak["osztaly"] == "10.B"]
print(osztaly_10B)


"""
3.feladat
diakok életkorának átlaga
"""
print("\n----------> 3.feladat >----------")
osszeg = 0
for diak in diakok:
    osszeg += diak["eletkor"]
atlag = osszeg / len(diakok)
print(f"A diakok átlag életkora: {atlag:.2f}")


"""
4.feladat
(egyik) legidősebb diák nevének és korának kiírása
"""
print("\n----------> 4.feladat >----------")
max_index = 0
max_kor = diakok[0]["eletkor"]
for index, diak in enumerate(diakok):
    if diak["eletkor"] > max_kor:
        max_kor = diak["eletkor"]
        max_index = index

print(f"A legidősebb diák életkora: {max_kor}, neve: {diakok[max_index]["vezeteknev"]} {diakok[max_index]["keresztnev"]}")
