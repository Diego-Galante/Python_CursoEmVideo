from time import sleep
def contador(a, b, c):
    print('-=' * 30)
    print(f'Contando de {a} até {b} de {abs(int(c))} em {abs(int(c))}')
    sleep(2)
    if c == 0:
        c = 1
    if a > b :
        for n in range (a, b - 1, -c):
            print(n, end = ' ')
            sleep(0.25)
    if c < 0:
        for n in range(a, b - 1, c):
            print(n, end=' ')
            sleep(0.25)
    if b >= a :
        if c < 0:
            c *= -1
        for n in range (a, b + 1, c):
            print(n, end = ' ')
            sleep(0.25)
    print('FIM!')
contador(1, 10, 1)
contador(10, 0 , 2)
print('-=' * 30)
print('Agora é a sua vez de personalizar a contagem!')
i = int(input('Início: '))
f = int(input('Fim: '))
p = int(input('Passo: '))
contador(i, f, p)
