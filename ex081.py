tabela = list()
while True:
    num = int(input('Digite um valor:'))
    tabela.append(num)
    cond = str(input('Quer continuar? [S/N]')).strip().upper()[0]
    if cond not in 'SN':
        cond = str(input('Quer continuar? [S/N]')).strip().upper()[0]
    if cond == 'N':
        break
tabela.sort(reverse = True)
print(f'Você digitou {len(tabela)} elementos')
print(f'Os valores em ordem decrescentes são {tabela}')
if 5 in tabela:
    print(f'O valor 5 faz parte da lista e está(ão) na posição(ões) ', end = '')
    for pos, c in enumerate(tabela):
        if c == 5:
            print(f'{pos + 1}ª',end = ' ')
else:
    print('O valor 5 não faz parte da lista')