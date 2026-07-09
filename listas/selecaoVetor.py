def imprimeVetor(A: list):
	for i in range(len(A)):
		if A[i] <= 10.0:
			print(f"A[{i}] = {A[i]:.1f}")

def main():
	A = []
	for _ in range(100):
		A.append(float(input()))

	imprimeVetor(A)

main()
