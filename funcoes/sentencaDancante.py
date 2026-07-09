def dancante(f: str) -> str:
    l = list(f)

    maiuscula = True
    for i in range(len(l)):
        if l[i] != " ":
            cod = ord(l[i])
            if maiuscula:
                if 97 <= cod <= 122: l[i] = chr(cod-32)
                maiuscula = False
            else:
                if 65 <= cod <= 90: l[i] = chr(cod+32)
                maiuscula = True

    return "".join(l)

def main():
    while True:
        try:
            frase = input()
            d = dancante(frase)
            print(d)
        except EOFError:
            break

main()
