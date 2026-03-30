print('---- PROGRESSÃO ARITMÉTICA ----')
a1 = int(input('Qual o primeiro termo da PA:'))
razao = int(input('Qual a razão da PA:'))
n = 0
termo = 0
progressao = list()
c = 0
while n != 10 :
    n = n + 1
    termo = a1 + (n - 1) * razao
    progressao.append(termo)
print('Os 10 primeiros termos dessa PA são: \n{} '.format(progressao))
pergunta = int(input('Quer saber mais quantos termos da PA:'))
ultimo = 0
while pergunta != 0 :
    while c != pergunta :
        ultimo = progressao[len(progressao) - 1]
        c = c + 1
        termo = ultimo + razao
        progressao.append(termo)
    print(progressao)
    c = 0
    pergunta = int(input('Quer saber mais quantos termos da PA:'))
print('-=' * 10)
print('PROGRAMA FINALIZADO')