# ex30.py : Write a recursive function to compute a^n.

def compute(a, b):
	if b==0:
		return 1
	elif b%2==0:
		return compute(a*a, b//2)
	else:
		return a * compute(a*a, (b-1)//2)

if __name__ == '__main__':
	a = 2
	b = 5

	print(f"{a}^{b} = {compute(a,b)}")
