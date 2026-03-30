print('---- PROGRESSÃO ARITMÉTICA ----')
a1 = int(input('Qual o primeiro termo da PA:'))
razao = int(input('Qual a razão da PA:'))
n = 0
termo = 0
progressao = list()
while n != 10 :
    n = n + 1
    termo = a1 + (n - 1) * razao
    progressao.append(termo)
print('Os 10 primeiros termos dessa PA são: \n{} '.format(progressao))