lista = ['Debrecen', 'Sopron', 'Pécs']

for index, elem in enumerate(lista):
    print(index, elem)

for index, elem in enumerate(lista):
    print(index, end='\t')
    print(type(index))

for x in enumerate(lista):
    print(x, end='\t')
    print(type(x))
