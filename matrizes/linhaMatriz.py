def matriz(M: list, l: int, t: str) -> float:
    soma = 0.0

    for i in range(len(M)):
        for j in range(len(M[0])):
            M[i][j] = float(input())
            if i == l: soma += M[i][j]
    
    if t == "S":
        print(f"{soma:.1f}")
    elif t == "M":
        media = soma / len(M[0])
        print(f"{media:.1f}")

def main():
    n = 12
    M = [[0] * n for i in range(n)]

    l = int(input())
    t = input()

    matriz(M, l, t)

main()
