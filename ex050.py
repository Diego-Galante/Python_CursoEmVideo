n = 0
for c in range (1, 7):
    s = int(input('Digite o {} valor inteiro:'.format(c)))
    if s % 2 == 0:
        n = n + s
print(n)