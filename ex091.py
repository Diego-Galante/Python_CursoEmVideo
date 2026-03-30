from random import randint
from time import sleep
jogos = {'jogador1': randint(1,6),'jogador2': randint(1,6),'jogador3': randint(1,6), 'jogador4': randint(1,6) }
print('Valores sorteados:')
for k,v in jogos.items():
    print(f'O {k} tirou {v}')
    sleep(1)
ordenado = sorted(jogos.items(),key = lambda item: item[1] ,reverse = True)
print('Ranking dos jogadores:')
for pos,j in enumerate(ordenado):
    print(f'{pos + 1}º lugar: {j[0]} com {j[1]}')

#TEM JEITO DE ORDENAR ATRAVES DO ITEMGETTER DA BIBLIOTECA OPERATOR
# ranking = sorted(jogos.items(), key=itemgetter[1] ,reverse = True)
