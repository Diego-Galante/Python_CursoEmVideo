def leiadinheiro(msg):
    while True:
        para = str(input(msg)).replace(',', '.').strip()
        if para.isalpha() or para == '':
            print(f'\033[0;31mERRO: "{para}" não é um preço válido\033[m')
        else:
            return float(para)

def leiaint(msg):
    while True:
        try:
            num = int(input(msg))
        except KeyboardInterrupt:
            print('O usuário preferiu não digitar esse número')
            break
        except:
            print('\033[0;31mERRO! Por favor, digite um número inteiro válido\033[m')
            continue
        else:
            return num

def leiafloat(msg):
    while True:
        try:
            numr = float(input(msg))
        except KeyboardInterrupt:
            print('O usuário preferiu não digitar esse número')
            return 0
        except:
            print('\033[0;31mERRO! Por favor, digite um número inteiro válido\033[m')
            continue
        else:
            return numr

