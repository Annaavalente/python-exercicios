def matriz(M: list, c: int, t: str) -> float:
    soma = 0.0

    for i in range(len(M)):
        for j in range(len(M[0])):
            M[j][i] = float(input())
            if j == c: soma += M[j][i]
    
    if t == "S":
        print(f"{soma:.1f}")
    elif t == "M":
        media = soma / len(M[0])
        print(f"{media:.1f}")

def main():
    n = 12
    M = [[0] * n for i in range(n)]

    c = int(input())
    t = input()

    matriz(M, c, t)

main()
