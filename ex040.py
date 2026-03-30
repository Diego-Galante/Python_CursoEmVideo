n1 = float(input('Primeira nota:'))
n2 = float(input('Segunda nota:'))
m = (n1 + n2)/2
if m < 5:
    print('\033[31mReprovado')
elif 5 <= m < 7:
    print('\033[32mRecuperação')
else:
    print('\033[34mAprovado')