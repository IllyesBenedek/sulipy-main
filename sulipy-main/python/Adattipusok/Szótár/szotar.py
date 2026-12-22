# üres szótár létrehozása
raktar = {}
print(raktar)

# szótár létrehozása adatokkal
diak = {
    'vezeteknev': 'Kiss',
    'keresztnev': 'Péter',
    'eletkor': 17,
    'menza': True

}

print(diak['eletkor'])
print(diak.get('eletkor'))
print('keresztnev' in diak)
diak["eletkor"] = 20
print(diak["eletkor"])
del diak['vezeteknev']
print(diak)
