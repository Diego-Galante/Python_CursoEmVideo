c = 0
menor = 0
maior = 0
dado = list()
galera = list()
while True:
    nome = str(input('Nome:'))
    peso = float(input('Peso:'))
    if c == 0 :
        maior = menor = peso
    else:
        if peso >= maior:
            maior = peso
        if peso <= menor:
            menor = peso
    dado.append(nome)
    dado.append(peso)
    galera.append(dado[:])
    dado.clear()
    c +=1
    cond = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    while cond not in 'SN':
        cond = str(input('Quer continuar? [S/N]'))
    if cond in 'N':
        break
print(f'O maior peso foi de {maior}kg.Peso de ', end = '')
for p in galera :
    if p[1] == maior:
        print(f'[{p[0]}]', end = ' ')
print()
print(f'O menor peso foi de {menor}kg.Peso de ',end = '')
for p in galera:
    if p[1] == menor:
        print(f'[{p[0]}]', end = ' ')
