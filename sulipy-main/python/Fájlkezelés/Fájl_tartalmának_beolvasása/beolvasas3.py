with open('autok_listaja.csv', 'r', encoding='UTF-8') as forrasfajl:
    for sor in forrasfajl:
        print(type(sor))
        print(sor.strip().split(','))

