from time import sleep
ordem = 10
maiornumero = 0
numero1 = float(input('Qual o primeiro valor: '))
numero2 = float(input('Qual o segundo valor: '))
while ordem != 5 and ordem > 0 :
    sleep(2)
    ordem = int(input('---- O QUE DESEJA FAZER COM OS VALORES? ---- \n[1]SOMAR \n[2]MULTIPLICAR \n[3]DESCOBRIR MAIOR \n[4]NOVOS VALORES \n[5]SAIR DO PROGRAMA \nQual opção:'))
    if ordem == 1 or ordem > 5:
        print('A soma dos valores é igual a {:.1f}'.format(numero1 + numero2))
    if ordem == 2:
        print('A multiplicação dos valores é igual a {:.1f}'.format(numero1 * numero2))
    if ordem == 3:
        if numero1 >= numero2:
            maiornumero = numero1
        if numero1 < numero2:
            maiornumero = numero2
        print('O maior valor é {:.1f}'.format(maiornumero))
    if ordem == 4:
        numero1 = float(input('Qual o primeiro valor: '))
        numero2 = float(input('Qual o segundo valor: '))
print('------ PROGRAMA FINALIZADO ------')



