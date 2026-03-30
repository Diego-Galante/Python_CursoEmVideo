tabela = ('Flamengo', 'Palmeiras','Cruzeiro','Bahia','Botafogo','Mirassol','São Paulo','Bragantino','Fluminense','Ceará','Corinthians','Atlético Mineiro','Internacional','Grêmio','Santos','Juventude','Vasco da Gama','Vitória','Fortaleza','Sport')
print('Os 5 primeiros colocados são:')
for c in range (0,5):
    print(f'{c + 1} - {tabela[c]}')
print('Os últimos 4 colocados são:')
for c in range (-4, 0):
    print(f'{c + 21} - {tabela[c]}')
print(f'A tabela em ordem alfabética: {sorted(tabela)}')
print(f'O time do Corinthians está na posição {tabela.index('Corinthians') + 1}ª da tabela')