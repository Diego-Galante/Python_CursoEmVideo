print('=-'*5, 'Palíndromo', '=-'*5)
frase = str(input('Escreva uma frase ou palavra:'))
fs = frase.lower().replace(' ', '')
t = len(fs)
palindromo = False
for c in range(0, t):
    if fs[c] == fs[t - c - 1]:
        palindromo = True
    else:
        palindromo = False
if palindromo:
    print('É um palíndromo')
else:
    print('Não é um palíndromo')