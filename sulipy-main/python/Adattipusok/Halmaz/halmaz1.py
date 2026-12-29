regeli = {'víz', 'tea', 'vaj', 'piritós'}
ebed = {'víz', 'halászlé', 'kenyér'}

print(regeli & ebed)
print(regeli | ebed)
print(regeli - ebed)
print(regeli ^ ebed)

gyumolcskosar = ['eper', 'alma', 'szilva', 'eper']
fajta = set()
for gyumolcs in gyumolcskosar:
    fajta.add(gyumolcs)

print(fajta)
