i = 0
cont = 0
soma = 0

while i < 6:
    x = float(input())
    if x > 0:
        cont += 1
        soma += x
    i += 1
    
media = soma / cont

print(f"{cont} valores positivos\n{media:.1f}")
