qtd = 0
soma = 0
for i in range(6):
    valor = float(input())
    if valor > 0:
        qtd += 1
        soma += valor
media = soma / qtd
print(f'{qtd} valores positivos')
print(f'{media:.1f}')