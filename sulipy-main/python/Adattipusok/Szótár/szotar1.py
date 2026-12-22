diak = {
    'vezeteknev': 'Kiss',
    'keresztnev': 'Péter',
    'eletkor': 17,
    'menza': True,
    'matek_jegyek': [5, 4, 4, 3, 5, 5]
}
for kulcs in diak:
    print(kulcs, diak[kulcs])

print(diak.values())
for ertek in diak.values():
    print(ertek)

print(diak.items())
for kulcs, ertek in diak.items():
    print(kulcs, ertek)
