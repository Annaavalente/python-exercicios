def somaLista(l: list) -> int:
	soma = 0
	for x in l:
		soma += x

	return soma

def jornada(e: list):
	atack = [0] * len(e)

	i = 0
	while i != -1 and i != len(e):
		atack[i] = 1
		antes = e[i]

		if e[i] > 0:
			e[i] -= 1

		if antes % 2 != 0:
			i += 1
		else:
			i -= 1

	return somaLista(atack), somaLista(e)

def main():
	n = int(input())
	e = list(map(int, input().split()))

	atacadas, carneiros = jornada(e)
	print(f"{atacadas} {carneiros}")

main()
