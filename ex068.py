from random import randint
cont = 0
while True :
    print('-' * 20)
    print('VAMOS JOGAR PAR OU IMPAR')
    print('-' * 20)
    somacond = str()
    n1 = int(input('Digite um valor: '))
    cond = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    while cond not in 'PI':
        cond = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    n2 = randint(0, 10)
    if (n1 + n2) % 2 == 0:
        somacond = 'PAR'
    else:
        somacond = 'IMPAR'
    print('-' * 20)
    print(f'Você jogou {n1} e o computador {n2}. Total de {n1 + n2} DEU {somacond}')
    print('-' * 20)
    if somacond[0] != cond :
        print('VOCÊ PERDEU!')
        print('=-' * 20)
        print(f'Você venceu {cont} vezes concecutivas')
        break
    elif somacond[0] == cond :
        print('VOCÊ GANHOU! \nVamos jogar novamente...')
        print('=-' * 20)
        cont += 1
