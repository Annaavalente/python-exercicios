i = 0
cont = 0

while i < 6:
    x = float(input())
    if x > 0:
        cont += 1
    i += 1
    
print(f"{cont} valores positivos")
