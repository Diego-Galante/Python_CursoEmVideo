tupla = ('ZERO','UM','DOIS','TRÊS','QUATRO','CINCO','SEIS','SETE','OITO','NOVE','DEZ','ONZE','DOZE','TREZE','QUATORZE','QUINZE','DEZESSEIS','DEZESSETE','DEZOITO','DEZENOVE','VINTE')
n = int(input('Digite um valor entre 0 e 20: '))
while not 0 <= n <= 20:
    n = int(input('TENTE NOVAMENTE.Digite um valor entre 0 e 20: '))
    print(f'Você digitou o número {tupla[n]}')