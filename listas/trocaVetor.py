def trocaVetor(N:list):
	i = 0
	j = 19
	while i < j:
		temp = N[i]
		N[i] = N[j]
		N[j] = temp
		i += 1
		j -= 1

def imprimeVetor(N:int):
	for i in range(len(N)):
		print(f"N[{i}] = {N[i]}")

def main():
	N = []
	for _ in range(20):
		N.append(int(input()))

	trocaVetor(N)
	imprimeVetor(N)

main()
