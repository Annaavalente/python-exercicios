codigo, quantidade = map(int, input().split())
valor = 0

if codigo == 1:
    valor += 4
elif codigo == 2:
    valor += 4.5
elif codigo == 3:
    valor += 5
elif codigo == 4:
    valor += 2
else:
    valor += 1.5
    
total = valor*quantidade

print(f"Total: R$ {total:.2f}")
