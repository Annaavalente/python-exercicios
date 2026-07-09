def findMin(x: list) -> int:
	menor = x[0]
	pos_menor = 0

	for i in range(1, len(x)):
		if x[i] < menor:
			menor = x[i]
			pos_menor = i

	return menor, pos_menor

def main():
	n = int(input())
	x = list(map(int, input().split()))

	menor, pos_menor = findMin(x)
	print(f"Menor valor: {menor}")
	print(f"Posicao: {pos_menor}")

main()
