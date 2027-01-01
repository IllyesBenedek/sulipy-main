# forrasfajl = open('szamozott_sorok.txt')

# forrasfajl.close()

with open('szamozott_sorok.txt', 'r') as forrasfajl:
    print(forrasfajl.name, forrasfajl.mode)
