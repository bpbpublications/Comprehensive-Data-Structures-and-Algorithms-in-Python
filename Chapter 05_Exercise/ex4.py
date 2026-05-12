# ex4.py

def func(a, b):
	if a == b:
		return a
	return a + b + func(a+1, b-1)

if __name__ == '__main__':
	print(func(4, 8))
	print(func(3, 8))
