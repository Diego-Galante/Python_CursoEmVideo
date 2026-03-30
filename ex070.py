print('-' * 20)
print('SUPERMERCADO COMPRAS')
print('-' * 20)
barato = str()
mais1000 = soma = c = baratovalor = 0
while True:
    cond = ' '
    c += 1
    produto = str(input('Nome do Produto: '))
    valor = int(input('Preço: R$'))
    if c == 1 :
        baratovalor = valor
        barato = produto
    if c != 1 and valor <= baratovalor :
        baratovalor = valor
        barato = produto
    if valor > 1000 :
        mais1000 += 1
    soma += valor
    while cond not in 'SN' :
        cond = str(input('Quer contibuar? [S/N] ')).strip().upper()[0]
    if cond == 'N' :
        break
print('-' * 10, 'FIM DO PROGRAMA', '-' * 10)
print(f'O total da compra foi R${soma}')
print(f'Temos {mais1000} produtos custando mais de R$1000')
print(f'O produto mais barato foi {barato} que custa R${baratovalor}')
