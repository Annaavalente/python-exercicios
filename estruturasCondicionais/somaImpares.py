X = int(input())
Y = int(input())
temp = 0
soma = 0

if X > Y:
    temp = Y + 1
    while temp < X:
        if temp % 2 != 0:
            soma += temp
        temp += 1
else:
    temp = X + 1
    while temp < Y:
        if temp % 2 != 0:
            soma += temp
        temp += 1

print(soma)
