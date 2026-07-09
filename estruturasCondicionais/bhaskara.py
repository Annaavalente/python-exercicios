A, B, C = map(float, input().split())
delta = B**2-4*A*C
if A!=0 and delta>=0:
	R1 = (-B + (delta)**0.5)/(2*A)
	R2 = (-B - (delta)**0.5)/(2*A)
	print(f"R1 = {R1:.5f}\nR2 = {R2:.5f}")
else:
	print("Impossivel calcular")
