# ex2.py

def func(a, b):
	if a > b:
		return 1000
	return a + func(a+1, b)

if __name__ == '__main__':
	print(func(3, 8))
