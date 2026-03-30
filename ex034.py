s = float(input('Qual o seu salário?'))
if s <= 1250:
    print('Seu salário terá um aumento de R${:.2f},Resultando em {:.2f}'.format(s*(15/100), (s*(15/100) + s)))
else :
    print('Seu salário terá um aumento de R${:.2f},Resultando em {:.2f}'.format(s*(10/100), (s*(10/100) + s)))