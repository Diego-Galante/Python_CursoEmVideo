linha1 =list()
linha2 = list()
linha3 = list()
matriz = list()
soma = c = 0
while True:
    if c <= 2:
        num = int(input(f'Digite um valor para [0, {c}]: '))
        linha1.append(num)
    if 3 <= c <= 5:
        num = int(input(f'Digite um valor para [1, {c - 3}]: '))
        linha2.append(num)
    if 6 <= c <= 8 :
        num = int(input(f'Digite um valor para [2, {c - 6 }]: '))
        linha3.append(num)
    if num % 2 == 0 :
        soma += num
    c +=1
    if c == 9:
        break
matriz.append(linha1)
matriz.append(linha2)
matriz.append(linha3)
print('=-' * 30)
for n in matriz:
    for p in range(0,3):
        print(f'[ {n[p]} ]',end = '')
    print()
print('=-' * 30)
print(f'a soma dos valores pares é {soma}')
print(f'A soma da segunda coluna é {matriz[0][2] + matriz[1][2] + matriz[2][2]}')
print(f'O maior valor da segunda linha é {max(linha2)}')
