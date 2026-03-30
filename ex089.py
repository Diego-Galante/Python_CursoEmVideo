notas = list()
nomes = list()
tudo = list()
while True:
    nomes.append(str(input('Nome: ')))
    notas.append(float(input('Nota 1: ')))
    notas.append(float(input('Nota 2: ')))
    nomes.append(notas[:])
    tudo.append(nomes[:])
    nomes.clear()
    notas.clear()
    while True:
        cond = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if cond in 'SN':
            break
    if cond == 'N':
        break
print('=-' * 30)
print('{:<5} {:<10} {:>8}'.format('NO.', 'NOME', 'MÉDIA'))
print('=-' * 30)
for pos,c in enumerate(tudo):
    print('{:<5} {:<10} {:>8}'.format(pos, c[0], (c[1][0] + c[1][1])/2))
print('=-' * 30)
while True:
    position = int(input('Mostrar as notas de qual aluno? (999 interrompe): '))
    while position > len(tudo) - 1:
        position = int(input('Mostrar as notas de qual aluno? (999 interrompe): '))
        if position == 999:
            break
    if position == 999:
        break
    print(f'Notas de {tudo[position][0]} são {tudo[position][1]}')
    print('-' * 30)
print('FINALIZANDO...')
