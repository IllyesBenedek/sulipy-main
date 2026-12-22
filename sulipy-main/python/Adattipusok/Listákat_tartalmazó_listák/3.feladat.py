import random

lista = []
for i in range(5):
    sor = []
    for j in range(3):
        sor.append(random.randint(-5, 5))
    lista.append(sor)

print(lista)

for sor in lista:
    for elem in sor[:]:
        if elem < 0:
            sor.remove(elem)

print(lista)
