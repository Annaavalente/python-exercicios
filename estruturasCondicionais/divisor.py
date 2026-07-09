# Este programa lê dois numeros (num1 e num2) e verifica
# se num1 é divisor de num2

# Declaração de variáveis
# int: num1, num2

# Passo 1. Ler os números
num1, num2 = map(int, input().split())

# Passo 2. Verificar se num1 é divisor de num2
# Passo 2.1. Se o resto for diferente de 0, não é div
if num2 % num1 != 0:
	# Passo 3. Imprimir mensagem
	print(f"{num1} não é divisor de {num2}")
# Passo 2.1. Caso contrário, é div
else:
	# Passo 3. Imprimir mensagem
	print(f"{num2} / {num1} = {num2//num1}")

# Conclusão: Programa permitiu praticar a leitura de dados, uso de operadores
# aritméticos e estruturas condicionais.
