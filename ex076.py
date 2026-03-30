lista = ('Leite', 10.50, 'Computador', 2000, 'Caderno', 20,'Borracha', 3.50, 'Relógio',100)
print('-'*40)
print('{:^40}'.format('LISTAGEM DE PREÇOS'))
print('-'*40)
for c in range (0,len(lista),2):
    print('{:<}{:^} R$ {:>}'.format(lista[c], '.' * (30 - len(lista[c])), lista[c + 1]))
print('-'* 40)