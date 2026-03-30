palavras = ('APRENDER', 'PROGRAMAR','LINGUAGEM','PYTHON','CURSO','GRATIS','ESTUDAR','PRATICAR','TRABALHAR','MERCADO','PROGRAMADOR','FUTURO')
palavra = str()
for n in palavras:
    palavra = palavras[n]
    print(f'\nNa palavra {palavra} temos ',end = '')
    for c in range (0, len(palavra)):
        if palavra[c] in 'AEIOU':
            print(f'{palavra[c]}', end = ' ')
