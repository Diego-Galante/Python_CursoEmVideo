def leiaint(msg):
    while True:
        p = str(input(msg))
        if p.isnumeric():
            return p
        else:
            print('ERRO!Digite um número')


n = leiaint('Digite um número:')
print(f'Você acabou de digitar o número {n}')
