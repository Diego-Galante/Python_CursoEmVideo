from random import randint
numerocomputador = randint(0, 10)
numerojogador = 11
totjogadas = 0
while numerocomputador != numerojogador:
    numerojogador = int(input('------Tente adivinhar o número entre 0 e 10 que pensei------ \nQual o número: '))
    totjogadas += 1
    if numerocomputador == numerojogador :
        print('ACERTOU! \nVOCÊ ACERTOU COM {} TENTATIVAS'.format(totjogadas))
    if numerocomputador != numerojogador :
        print('ERROU! \nTENTE NOVAMENTE' )