tot = 0
media = 0
contadornum = 0
lista = list()
continuar = str()
print('---- DESCUBRA A MÉDIA,O MAIOR E O MENOR ----')
resposta = str(input('Quer começar? \n[S/N]:')).strip()[0]
if resposta.lower() == 'n' :
    print('PROGRAMA FINALIZADO')
if resposta.lower() == 's' :
    while continuar.lower() != 'n' :
        numero = int(input('NÚMERO:'))
        continuar = str(input('QUER CONTINUAR[S/N]:')).lower().strip()[0]
        tot = tot + numero
        contadornum = contadornum + 1
        lista.append(numero)
    menor = sorted(lista)
    maior = sorted(lista , reverse = True)
    media = tot / contadornum
    print('A média dos números digitados foi {:.2f}'.format(media))
    print('O maior número digitado foi {}'.format(maior[0]))
    print('O menor número digitado foi {}'.format(menor[0]))
