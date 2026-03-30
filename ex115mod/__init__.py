def leiaint(msg):
    while True:
        try:
            num = int(input(msg))
        except:
            print('\033[0;31mERRO! Por favor, digite um número inteiro válido\033[m')
        else:
            if 0 < num < 4:
                return num
            else:
                print('\033[0;31mERRO! Por favor, digite um número inteiro válido\033[m')

def leiaidade(msg):
    while True:
        try:
            num = int(input(msg))
        except:
            print('\033[0;31mERRO! Por favor, digite um número inteiro válido\033[m')
        else:
            return num


import json
import os
if os.path.exists('tabela.json'):
    with open('tabela.json', 'r') as f:
        tabela = json.load(f)
else:
    tabela = list()
def lista():
    while True:
        print('-' * 50)
        print(f'{"MENU PRINCIPAL":^50}')
        print('-' * 50)
        print('\033[0;32m1\033[m- \033[0;34mVer pessoas cadastradas\033[m')
        print('\033[0;32m2\033[m- \033[0;34mCadastrar nova pessoa\033[m')
        print('\033[0;32m3\033[m- \033[0;34mSair do Sistema\033[m')
        print('-' * 50)
        opcao = leiaint('\033[0;32mSua opção:\033[m')
        if opcao == 1:
            print('-' * 50)
            print(f'{"PESSOAS CADASTRADAS":^50}')
            print('-' * 50)
            for c in tabela:
                print(f'{c["nome"]:<35} \t{c["idade"]} anos\t')

        if opcao == 2:
            print('-' * 50)
            print(f'{"NOVO CADASTRO":^50}')
            print('-' * 50)
            dicionario = {'nome':str(input('Nome: ')), 'idade':leiaidade('Idade: ')}
            tabela.append(dicionario.copy())
            with open('tabela.json', 'w') as f:
                json.dump(tabela, f)
            dicionario.clear()

        if opcao == 3:
            print('-' * 50)
            print(f'{"Saindo do sistema... Até logo!":^50}')
            print('-' * 50)
            break




