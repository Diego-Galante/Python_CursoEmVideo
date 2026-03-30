from random import choice
from time import sleep
print('Vamos Jogar Jokenpô!')
ec = str(choice(['pedra', 'papel', 'tesoura']))
print('Já escolhi o meu')
ej = str(input('Qual você escolhe?\nPedra, Papel ou Tesoura:'))
ejj = ej.lower()
print('PROCESSANDO.....')
sleep(3)
if ec == 'pedra' and ejj == 'tesoura' or ec == 'tesoura' and ejj == 'papel' or ec == 'papel' and ejj == 'pedra':
    print('Eu venci.Você escolheu {} e eu {}'.format(ejj.upper(), ec.upper()))
elif ec == ejj:
    print('Empatamos.Você escolheu {} e eu {}'.format(ejj.upper(), ec.upper()))
else:
    print('Você venceu.Eu escolhi {} e você {}'.format(ec.upper(), ejj.upper()))