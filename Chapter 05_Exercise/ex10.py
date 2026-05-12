# ex10.py

def count(n, d):
	if n == 0:
		return 0
	elif n%10 == d:
		return 1 + count(n//10, d)
	else:
		return count(n//10, d)

if __name__ == '__main__':
	print(count(123212, 2))
