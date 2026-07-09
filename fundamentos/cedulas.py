N=int(input())
total=N
cem=N//100
N=N%100
cinquenta=N//50
N=N%50
vinte=N//20
N=N%20
dez=N//10
N=N%10
cinco=N//5
N=N%5
dois=N//2
N=N%2
um=N//1
N=N%1
print(f"{total}\n{cem} nota(s) de R$ 100,00\n{cinquenta} nota(s) de R$ 50,00\n{vinte} nota(s) de R$ 20,00\n{dez} nota(s) de R$ 10,00\n{cinco} nota(s) de R$ 5,00\n{dois} nota(s) de R$ 2,00\n{um} nota(s) de R$ 1,00")
