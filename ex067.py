while True:
    n = int(input('Quer ver a tabuada de qual valor?'))
    cont = 0
    if n <= 0 :
        break
    print('-' * 20)
    while cont < 10:
        cont += 1
        print(f'{n} X {cont} = {n * cont}')
    print('-' * 20)
print('PROGRAMA ENCERRADO')