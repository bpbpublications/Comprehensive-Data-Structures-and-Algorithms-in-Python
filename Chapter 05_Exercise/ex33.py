# ex33.py : Write a recursive function to find the Binomial coefficient C(n,k).

def BC(n, k):
	if k==0 or k==n:
		return 1

	return BC(n-1,k-1) + BC(n-1,k)

if __name__ == '__main__':
	n = 3
	k = 2

	print(f"C({n},{k}) = {BC(n,k)}")
