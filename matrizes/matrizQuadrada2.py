# Este programa lê um número inteiro n (0 ≤ n ≤ 100) que corresponte a ordem
# de uma matriz M de inteiros e constrói uma matriz simétrica.

# Essa função gera a matriz
def geraMatriz(n: int) -> list:
    M = [[0] * n for _ in range(n)] 
    
    for i in range(n): # linha
        for j in range(i, n): # coluna
            M[i][j] = M[j][i] = j - i + 1

    return M

# Essa função imprime a saída
def imprime(M: list):
    
    for i in range(len(M)):
        for j in range(len(M[0])):
            
            if j == len(M[0]) - 1:
                print(f"{M[i][j]:>3}", end= "")
            else:
                print(f"{M[i][j]:>3}", end= " ")
        
        print()
    
    print()

# Essa função lê a entrada e chama funções
def main():
    n = int(input())
    
    while n != 0:
        M = geraMatriz(n)
        imprime(M)
        n = int(input())

main()
