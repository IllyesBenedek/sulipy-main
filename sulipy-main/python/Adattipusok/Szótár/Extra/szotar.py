diakok = [
    {"név": "Ádám", "életkor": 17},
    {"név": "Hanna", "életkor": 19},
    {"név": "levente"}
]

for diak in diakok:
    if "név" in diak and "életkor" in diak:
        print(f'{diak["név"]}: {diak["életkor"]}')

for diak in diakok:
    print(f'{diak.get("név", "nincs adat")}: {diak.get("életkor", "nincs adat")}:')
print()

for diak in diakok:
    print(f'{diak.setdefault("név", "nincs adat")}: {diak.setdefault("életkor", "nincs adat")}:')
print(diakok)
