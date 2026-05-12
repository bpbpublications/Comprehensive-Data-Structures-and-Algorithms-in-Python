# ex9.py

def func(n):
	return n%10 + func(n//10) if n else 0

if __name__ == '__main__':
	print(func(14837))
