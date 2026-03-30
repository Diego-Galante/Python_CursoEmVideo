frase = str(input('DIGITE UMA FRASE:')).strip()
print('Aparece {} vezes a letra A'.format(frase.lower().count('a')))
print('A letra A aparece pela primeira vez na posição {}'.format(frase.lower().find('a') + 1))
print('A letra A aparece pela última vez na posição {}'.format(frase.lower().rfind('a') + 1))