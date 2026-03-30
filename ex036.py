valor = float(input('Qual o valor da casa:'))
sal = float(input('Qual o seu salário:'))
ano = float(input('Em quantos anos vai pagar:'))
if valor/(ano*12) < sal*(30/100):
    print('A prestação mensal será de R${:.2f} \n EMPRÉSTIMO APROVADO'.format(valor/(ano*12)))
else:
    print('A prestação mensal será de R${:.2f} \n EMPRÉSTIMO NEGADO'.format(valor/(ano*12)))