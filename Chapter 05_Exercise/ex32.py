# ex32.py : Write recursive functions to find values of floor of log N base 2 and floor of log N base b.

def log2(num):
	  if num == 1:
		   return 0
	  return 1 + log2(num//2)

def logN(num, base):
	if num < base:
		return 0
	return 1 + logN(num//base,base)

if __name__ == '__main__':
	n = 8
	print(f"Floor of log {n} base 2 = {log2(n)}")

	n = 81
	b = 3
	print(f"Floor of log {n} base {b} = {logN(n,b)}")
