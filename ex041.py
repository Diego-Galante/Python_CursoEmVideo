from datetime import date
i = int(input('Qual ano de nascimento:'))
a = date.today().year
if a - i <= 9:
    print('Categoria Mirim')
elif 9 < a - i <= 14:
    print('Categoria Infantil')
elif  14 < a - i <= 19:
    print('Categoria Júnior')
elif 19 < a - i <= 20:
    print('Categoria Sênior')
else:
    print('Categoria Master')