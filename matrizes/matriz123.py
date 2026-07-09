def imprime(M: list):
	
	for i in range(len(M)):
		for j in range(len(M[0])):
			print(f"{M[i][j]}", end="")
		print()

def geraMatriz(n: int) -> list:
	M =[[3] * n for _ in range (n)]

	for k in range(n):
		M[k][k] = 1

	for i in range(n):
		M[i][n - 1 - i] = 2

	return M

def main():
	while True:
		try:
			n = int(input())
			M = geraMatriz(n)
			imprime(M)

		except EOFError:
			break

main()
