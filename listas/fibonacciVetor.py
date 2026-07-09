def Fibonacci():
	F = [0] *61
	F[1] = 1
	for i in range(2, len(F)):
		F[i] = F[i-1] + F[i-2]
	return F

def imprimeFibonacci(T: int, F: list):
	for _ in range(T):
		n = int(input())
		print(f"Fib({n}) = {F[n]}")

def main():
	F = Fibonacci()
	T = int(input())
	imprimeFibonacci(T, F)

main()
