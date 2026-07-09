def preencheVetor(v:int):
	N = [0] * 10
	N[0] = v

	for i in range(1, len(N)):
		N[i] = N[i-1] * 2

	return N

def imprimeVetor(X:list):
	for i in range(len(X)):
		print(f"N[{i}] = {X[i]}")

def main():
	v = int(input())
	N = preencheVetor(v)
	imprimeVetor(N)

main()
