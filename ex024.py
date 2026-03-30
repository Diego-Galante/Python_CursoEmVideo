frase = str(input('Qual o nome da sua cidade:')).strip()
dividido = frase.lower().split()
print('Sua cidade começa com santo? {}'.format('santo' in dividido[0]))