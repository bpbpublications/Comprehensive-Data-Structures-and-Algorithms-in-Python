# ex46.py : Write a recursive function that returns nth triangular number.

def triangular_number(n):
	if n == 1:
		return 1
	return n + triangular_number(n-1)

if __name__ == '__main__':
	n = 4

	print(triangular_number(n))
