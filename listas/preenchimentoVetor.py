def preencheVetor(v: int, n: list):
    n.insert(0, v)

    for i in range(1, len(n)):
        n[i] = n[i-1] * 2

    return n

def impressao(n: list):
    for i in range(len(n)):
        print(f"N[{i}] = {n[i]}")

def main():
    v = int(input())
    n = [0] * 9

    preencheVetor(v, n)
    impressao(n)

main()
