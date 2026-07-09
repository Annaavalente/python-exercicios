def preencheVetor(T: int):
	N = [0] * 1000
	valor = 0
	for i in range(1000):
		if valor == T:
			valor = 0
		N[i] = valor
		valor += 1

	return N

def imprimeVetor(N):
	for i in range(len(N)):
		print(f"N[{i}] = {N[i]}")

def main():
	T = int(input())
	N = preencheVetor(T)
	imprimeVetor(N)

main()
