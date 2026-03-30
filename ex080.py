tabela = list()
c =  0
while True :
    n = 0
    c += 1
    num = int(input('Digite um valor:'))
    if c == 1:
        print('Adicionado ao final da lista...')
        tabela.append(num)
    else:
        if num >= max(tabela):
            print('Adicionado ao final da lista')
            tabela.append(num)
        elif num <= min(tabela):
            print('Adicionado na posição 0')
            tabela.insert(0, num)
        else:
            while True:
                n += 1
                if num < tabela[n]:
                    print(f'Adicionado na posição {n}')
                    tabela.insert(n, num)
                    break
    if c == 5:
        break
print(f'Os valores digitados em ordem foram {tabela}')