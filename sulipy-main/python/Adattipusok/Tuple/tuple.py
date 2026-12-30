# tuple létrehozása
pelda_tuple = (0, 5)
print(pelda_tuple, end='\t')
print(type(pelda_tuple))

pelda_tuple2 = 2, 4
print(pelda_tuple2, end='\t')
print(type(pelda_tuple2))

# tuple kicsomagolása
x, y = pelda_tuple
print('x =', x, type(x))
print('y =', y, type(y))


# tuple tulajdonságai
pelda_tuple3 = (1, 3.2, True, 'alma')
print(pelda_tuple3, end='\t')
print(type(pelda_tuple3))

print(pelda_tuple3[2])
# pelda_tuple3[2] = False

# gyakorlati alkalmazása
KEK = (0, 0, 255)
FHD = (1920, 1080)
HD = (1280, 720)
