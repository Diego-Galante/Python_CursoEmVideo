linha1 = list()
linha2 = list()
linha3 = list()
matriz = list()
c = 0
while True:
    while 0 <= c < 3:
        num = int(input(f'Digite um valor para [0, {c}]: '))
        linha1.append(num)
        c += 1
    while 3 <= c < 6:
        num = int(input(f'Digite um valor para [1, {c - 3}]: '))
        linha2.append(num)
        c += 1
    while 6 <= c < 9:
        num = int(input(f'Digite um valor para [2, {c - 6}]: '))
        linha3.append(num)
        c += 1
        if c == 9:
            break
    if c == 9:
        break
matriz.append(linha1)
matriz.append(linha2)
matriz.append(linha3)
for p in matriz[0]:
    print('[ {:^2} ]'.format(p), end = '')
print()
for p in matriz[1]:
    print('[ {:^2} ]'.format(p),end = '')
print()
for p in matriz[2]:
    print('[ {:^2} ]'.format(p), end = '')
