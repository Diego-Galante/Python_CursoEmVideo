tabela = list()
pares = list()
impares = list()
while True:
    num = int(input('Digite um valor:'))
    tabela.append(num)
    while True:
        cond = str(input('Quer continuar? [S/N] ' )).upper().strip()[0]
        if cond in 'SN':
            break
    if cond == 'N':
        break
for c in tabela:
    if c % 2 == 0:
        pares.append(c)
    else:
        impares.append(c)
print(f'A lista completa é {tabela}')
print(f'A lista dos pares é {pares}')
print(f'A lista dos ímpares é {impares}')
