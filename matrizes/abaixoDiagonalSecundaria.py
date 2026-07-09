def preenche(M: list):
    for i in range(len(M)):
        for j in range(len(M[0])):
            M[i][j] = float(input())

def calcula(o: str, M: list):
    soma = 0.0
    
    for i in range(11, 0, -1):
        for j in range(11, 11 - i, -1):
            soma += M[i][j]

    if o == "S":
        print(f"{soma:.1f}")
    elif o == "M":
        print(f"{soma/66:.1f}")

def main():
    n = 12
    M = [[0] * n for i in range(n)]
    o = input().strip().upper()

    preenche(M)
    calcula(o, M)

main()
