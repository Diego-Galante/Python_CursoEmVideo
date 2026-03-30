from datetime import date
data = date.today()
ano = data.year
tabela = {'nome': str(input('Nome: ')), 'idade': ano - int(input('Ano de nascimento: ')), 'ctps': int(input('Carteira de Trabalho (0 não tem): '))}
if tabela['ctps'] != 0:
    tabela['contratação'] = int(input('Ano de contratção: '))
    tabela['salário'] = int(input('Salário: R$'))
    anonasc = ano - tabela['idade']
    idadetrabalho = tabela['contratação'] - anonasc
    tabela['aposentadoria'] = idadetrabalho + 35
for k,v in tabela.items():
    print(f'{k} tem o valor {v}')

