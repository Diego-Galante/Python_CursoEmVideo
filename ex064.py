from time import sleep
tot = 0
numero = int(input('Digite números que irei soma-los no final:'))
print('Quando quiser parar o programa digite 999')
while numero != 999 :
    tot = tot + numero
    numero = int(input(':'))
print('SOMANDO...')
sleep(3)
print('A soma de todos os números digitados(sem contar o 999) foi \n{}'.format(tot))


