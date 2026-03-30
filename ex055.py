lista = list()
for c in range(0,5):
    peso = float(input('Qual o seu peso:'))
    lista.append(peso)
lista.sort()
print('O menor peso registrado é {}'.format(lista[0]))
print('O maior peso registrado é {}'.format(lista[len(lista) - 1]))
