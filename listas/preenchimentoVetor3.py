def preencheVetor(X: float):
	N = [0] * 100
	N[0] = X
	for i in range(1, len(N)):
		N[i] = N[i-1] / 2

	return N

def imprimeVetor(N: int):
	for i in range(len(N)):
		print(f"N[{i}] = {N[i]:.4f}")

def main():
	X = float(input())
	N = preencheVetor(X)
	imprimeVetor(N)

main()
