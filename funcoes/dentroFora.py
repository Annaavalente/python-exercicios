def inverte(f: list, inicio: int, fim: int):
    i = inicio
    j = fim

    while i < j:
        temp = f[i]
        f[i] = f[j]
        f[j] = temp
        i += 1
        j -= 1

def decifra(f: str) -> str:
    f = list(f)
    inverte(f, 0, (len(f)//2) - 1)
    inverte(f, len(f)//2, len(f)-1)
    return "".join(f)

def main():
    n = int(input())
    for i in range(n):
        frase = input()
        print(decifra(frase))

main()
