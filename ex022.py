frase = str(input('Digite seu nome completo:')).strip()
print('Seu nome com todas as letras maiusculas é {}'.format(frase.upper()))
print('Seu nome com todas as letras minusculas é {}'.format(frase.lower()))
nome = frase.split()
print('SEU NOME TEM {} LETRAS'.format(len(''.join(nome))))
print('SEU PRIMEIRO NOME TEM {} LETRAS'.format(len(nome[0])))
#print('SEU NOME TEM {} LETRAS'.format(len(frase) - frase.count(' ')))






