from pprint import pformat

adatok = {
    'diakok': [
        {
            'nev': "Kiss Péter",
            'e-mail': ["kiss@suli.hu", "petike@otthoni.hu"],
            'cim': {
                'varos': 'Sopron',
                'kozterulet': 'Fő utca',
                'hazszam': 7
            },
            'kollegista': True
        },
        {
          'nev': "Nagy Zoé",
          'e-mail': None,
          'cim': {
              'varos': 'Sopron',
              'kozterulet': 'Petőfi tér',
              'hazszam': 3
          },
          'kollegista': False
        }
    ]
}

szoveg = pformat(adatok["diakok"], sort_dicts=False)
eltavolitando_karalterek = ["[", "]", "{", "}", "'"]
for karakter in eltavolitando_karalterek:
    szoveg = szoveg.replace(karakter, '')

print(szoveg)
