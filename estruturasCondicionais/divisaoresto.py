# Este programa lê uma lista de dois números, verifica
# qual é maior, calcula a divisão do maior pelo menor
# e imprime quociente e o resto da divisão

# Declaração de variáveis:
# list: num
# int: num[0], num[1]

# Passo 1. Ler a lista
num = list(map(int, input().split()))

# Passo 2. Ímprimir uma saída conforme um dos casos
if num[0] > num[1]: # Caso o primeiro seja maior
	print(f"{num[0]} / {num[1]} = {num[0] // num[1]} e {num[0]} % {num[1]} = {num[0] % num[1]}")
else: # Caso o segundo seja maior ou eles sejam iguais
	print(f"{num[1]} / {num[0]} = {num[1] // num[0]} e {num[1]} % {num[0]} = {num[1] % num[0]}")

# Conclusão: Programa possibilitou a prática do uso de listas, estruturas condicionais
# e operadores aritméticos.
