n = int(input('Quantos elementos da sequência e Fibonacci você quer ver:'))
contador = 2
sequencia = [0,1]
proximo = 0
if n > 2:
    while contador != n :
        contador = contador + 1
        proximo = sequencia[contador - 3] + sequencia [contador - 2]
        sequencia.append(proximo)
print(sequencia)


