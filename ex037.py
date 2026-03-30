num = int(input('Escreva um número inteiro:'))
print('''Escolha uma das bases para conversão:
[1] binário
[2] octal
[3] hexadecimal''')
opção = int(input('Sua opção:'))
# o [2:] é para tirar o código que o python coloca quando converte numero em outra base
if opção == 1:
    print('{} em binário é {}'.format(num, bin(num)[2:]))
elif opção == 2:
    print('{} convertido em octal é {}'.format(num, oct(num)[2:]))
elif opção == 3:
    print('{} convertido em hexadecimal é {}'.format(num, hex(num)[2:]))
else:
    print('Nenhuma base selecionada')