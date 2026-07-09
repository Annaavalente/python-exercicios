def imprime(M: list):
	
	for i in range(len(M)):
		for j in range(len(M[0])):
			if j != len(M[0]) - 1:
			    print(f"{M[i][j]:>3}", end=" ")
			else:
			    print(f"{M[i][j]:>3}", end="")
		print()
	print()

def geraMatriz(n: int) -> list:
	M = [[0] * n for i in range(n)]

	li = ci = 0
	lf = cf = n - 1

	for camada in range(1, (n + 1) // 2 + 1):
		for j in range(ci, cf + 1):
			M[li][j] = M[lf][j] = camada

		for i in range(li + 1, lf):
			M[i][ci] = M[i][cf] = camada

		li += 1
		ci += 1
		lf -= 1
		cf -= 1

	return M

def main():
	n = int(input())

	while n != 0:
		M = geraMatriz(n)
		imprime(M)

		n = int(input())

main()
