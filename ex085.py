tudo = list()
pares = list()
impares = list()
for c in range (0, 7):
    num = int(input(f'Digite o {c + 1}o. valor:'))
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)
pares.sort()
impares.sort()
tudo.append(pares)
tudo.append(impares)
print(f'Os valores pares digitados são {tudo[0]}')
print(f'Os valores impares digitados são {tudo[-1]}')
