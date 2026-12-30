# összefüzés
angol = ['cat', 'dog', 'mouse']
magyar = ('ház', 'ól', 'pince')
nemet = {'rufen', 'fangen', 'suchen'}

nyelvek = [*angol, *magyar, *nemet]
print(f'{nyelvek=}')

# többszörös értékadás
a, b, c = 1, 2, 3
print(f'{a=}, {b=}, {c=}')

# csere
a = 100
b = 200
a, b = b, a
print(f'{a=}, {b=}')
