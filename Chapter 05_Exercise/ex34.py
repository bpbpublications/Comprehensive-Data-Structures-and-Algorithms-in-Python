# ex34.py : Write a recursive function to compute Ackermann's function A(m,n).

def A(m, n):
	if m==0:
		return n+1
	elif n==0:
		return A(m-1,1)
	else:
		return A(m-1,A(m,n-1))

if __name__ == '__main__':
	m = 3
	n = 2

	print(f"A({m},{n}) = {A(m,n)}")
