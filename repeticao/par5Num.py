i = 1
cont = 0

while i <= 5:
    x = int(input())
    if x % 2 == 0:
        cont += 1
    i += 1
    
print(f"{cont} valores pares")
