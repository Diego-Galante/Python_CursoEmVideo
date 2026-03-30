print('Controle de Terrenos')
print('-' * 30)
lrg = float(input('LARGURA (m): '))
comp = float(input('COMPRIMENTO (m): '))
def area(a, b):
    print(f'A área de um terreno {a} x {b} é de {a*b:.2f}m²')
area(lrg, comp)
