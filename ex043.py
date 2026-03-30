print('Calcuador de IMC')
a = float(input('Qual a sua altura em metros:'))
p = float(input('Qual o seu peso em kg:'))
imc = p/(a**2)
if imc < 18.5:
    print('Está abaixo do peso')
elif 18.5 <= imc < 25:
    print('Peso ideal')
elif 25 <= imc < 30:
    print('Sobrepeso')
elif 30 <= imc < 40:
    print('Obesidade')
else:
    print('Obesidade morbida')