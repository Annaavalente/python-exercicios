def contaLEDs(v: str) -> int:
	leds = 0

	for i in range(len(v)):
		if v[i] == "1":
			leds += 2
		elif v[i] == "2" or v[i] == "3" or v[i] == "5":
			leds += 5
		elif v[i] == "4":
			leds += 4
		elif v[i] == "6" or v[i] == "9" or v[i] == "0":
			leds += 6
		elif v[i] == "7":
			leds += 3
		else:
			leds += 7
	
	return leds

def main():
	n = int(input())

	for _ in range(n):
		v = input()
		leds = contaLEDs(v)
		print(f"{leds} leds")

main()
