lista = list()
for q in range (0, 5):
    n = int(input('Digite um valor:'))
    lista.append(n)
print(f'os valores digitados foram {lista}')
print(f'O maior valor digitado foi {max(lista)} que está nas posições ', end = '')
for p, c in enumerate(lista):
    if c == max(lista):
        print(f'{p + 1}ª', end = ' ')
print(f'\nO menor valor digitado foi {min(lista)} que está nas posições ', end = ' ')
for p, c in enumerate(lista):
    if c == min(lista):
        print(f'{p + 1}ª', end = ' ')