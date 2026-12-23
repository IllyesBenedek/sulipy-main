import random
from pprint import pprint

vezeteknevek = ["Kiss", "Horváth", "Szabó", "Pethő", "Szalai", "Nagy"]
keresztnevek = ["Petra", "Ádám", "Levente", "Zoé", "Hanna"]
telepulesek = ["Sopron", "Fertőszentmiklós", "Harka", "Kópháza",
               "Fertőd", "Újkér"]
utcak = ["Fő", "Kossuth", "Győri", "Petőfi", "Vadvirág", "Iskola"]

diakok = []

for i in range(8):
    diak = {
        "név": random.choice(vezeteknevek) + " "
        + random.choice(keresztnevek),
        "életkor": random.randint(14, 19),
        "évfolyam": random.randint(9, 12),
        "osztály": random.choice(["A", "B", "C", "D"]),
        "cím": {
            "település": random.choice(telepulesek),
            "utca": random.choice(utcak),
            "házszám": random.randint(1, 50)
        }
    }
    diakok.append(diak)

pprint(diakok, sort_dicts=False)
