# becsomagolas
*a, = 1, 2
print(f'{a=}')
print()

a, *b = 1, 2, 3
print(f'{a=}, {b=}')

elso, *kozepso, utolso = 1, 2, 3, 4, 5
print(f'{elso=}, {kozepso=}, {utolso=}')

# kicsomagolas
elso, *kozepso, utolso = ['alma', 'körte', 'banán', 'szilva']
print(f'{elso=}, {kozepso=}, {utolso=}')
