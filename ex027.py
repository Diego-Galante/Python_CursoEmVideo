frase = str(input('DIGITE SEU NOME COMPLETO:'))
div = frase.split()
print('SEU PRIMEIRO NOME É {}'.format(div[0]))
print ('SEU ÚLTIMO NOME É {}'.format(div[len(div) - 1]))