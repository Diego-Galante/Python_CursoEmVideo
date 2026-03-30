c = 0
pares = ()
'''while c != 4:
    c += 1
    n = tuple(input('Digite um valor:'))
    if c == 1:
        tabela = n
    else:
        tabela = tabela + n'''
tabela = (input('Digite um valor:'),input('Digite um valor:'),input('Digite um valor:'),input('Digite um valor:'))
print(f'O valor 9 apareceu {tabela.count(9)}')
for n in range (0, 4):
    if '3' in tabela[n]:
        print(f'O valor 3 apareceu na {tabela.index('3') + 1}ª posição')
    if n == 3 and '3' not in tabela[n]:
        print('O valor não foi digitado em nenhuma posição')
for n in range(0,4):
    if int(tabela[n]) % 2 == 0:
        pares += tuple(tabela[n])
print(f'Os valores pares foram {sorted(pares)}')


