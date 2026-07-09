salario_inicial = float(input())
novo_salario = 0
percentual = 0

if salario_inicial <= 400:
    novo_salario += (salario_inicial + (salario_inicial * 15 / 100))
    percentual = 15
elif salario_inicial <= 800:
    novo_salario += (salario_inicial + (salario_inicial * 12 / 100))
    percentual = 12
elif salario_inicial <= 1200:
    novo_salario += (salario_inicial + (salario_inicial * 10 / 100))
    percentual = 10
elif salario_inicial <= 2000:
    novo_salario += (salario_inicial + (salario_inicial * 7 / 100))
    percentual = 7
else:
    novo_salario += (salario_inicial + (salario_inicial * 4 / 100))
    percentual = 4

reajuste_ganho = novo_salario - salario_inicial

print(f"Novo salario: {novo_salario:.2f}\nReajuste ganho: {reajuste_ganho:.2f}\nEm percentual: {percentual} %")
