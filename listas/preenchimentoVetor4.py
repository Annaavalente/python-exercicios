def imprime(l: list, nome: str):
	for i in range(len(l)):
		print(f"{nome}[{i}] = {l[i]}")

def main():
	par = []
	impar = []

	for _ in range(15):
		num = int(input())

		if num % 2 == 0:
			par.append(num)

			if len(par) == 5:
				imprime(par, "par")
				par.clear()

		else:
			impar.append(num)
			
			if len(impar) == 5:
				imprime(impar, "impar")
				impar.clear()

	imprime(impar, "impar")
	imprime(par, "par")

main()
