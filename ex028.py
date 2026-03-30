from random import choice
escolhido = int(choice([0, 1, 2, 3, 4, 5]))
n = int(input('Qual número de 0 a 5 você acha que eu pensei?'))
if n == escolhido:
    print('Você acertou')
else:
    print('Você perdeu, eu tinha pensado no número {}'.format(escolhido))
