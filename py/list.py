lista = []
for i in range(10):
    valor = int(input())
    if valor == 0 or valor < 0:
        valor = 1
    lista.append(valor)

i = 0
for valor in lista:
    print(f'X[{i} ] = {valor}')
    i += 1
