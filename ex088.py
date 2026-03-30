jogo = list()
todo = list()
from random import randint
from time import sleep
jogadas = int(input('Quantos jogos você quer que eu sorteie? '))
print(f'SORTEANDO {jogadas} JOG0S')
print('=-' * 30)
for n in range (0, jogadas):
    for c in range (0,6):
        num = randint(0, 60)
        if num in jogo:
            while num in jogo:
                num = randint(0, 60)
            jogo.append(num)
        else:
            jogo.append(num)
    jogo.sort()
    todo.append(jogo[:])
    jogo.clear()
    print(f'Jogo {n + 1}: {todo[n]}')
    sleep(1)
print('=-' * 30)
