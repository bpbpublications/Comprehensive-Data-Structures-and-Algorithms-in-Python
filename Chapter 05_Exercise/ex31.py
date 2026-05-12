# ex31.py : Write a recursive function to multiply two numbers by Russian peasant method.

def multiplication(a, b):
	if a==0: # if we write if a==1: return b then 0 * b can not be computed, so this condition
		return 0

	if a%2!=0: # if a is odd
		return b + multiplication(a//2, b*2)

	return multiplication(a//2, b*2)

if __name__ == '__main__':
	a = 19
	b = 25

	print(f"{a}*{b} by russian peasant method = {multiplication(a,b)}")
