i = 1
cont_par = cont_impar = cont_positivo = cont_negativo = 0

while i <= 5:
    num = int(input())
    if num % 2 == 0:
        cont_par += 1
    else:
        cont_impar += 1
    
    if num > 0:
        cont_positivo += 1
    elif num < 0:
        cont_negativo += 1
    i += 1
    
print(f"{cont_par} valor(es) par(es)\n{cont_impar} valor(es) impar(es)\n{cont_positivo} valor(es) positivo(s)\n{cont_negativo} valor(es) negativo(s)")
