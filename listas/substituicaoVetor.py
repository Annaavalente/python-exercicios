def substituiVetor(x: list):
    for i in range(len(x)):
        if x[i] <= 0: x[i] = 1

    return x

def impressao(x: list):
    substituiVetor(x)
    
    for i in range(len(x)):
        print(f"X[{i}] = {x[i]}")

def main():
    x = []
    for i in range(10):
        num = int(input()) 
        x.append(num)

    impressao(x)

main()
