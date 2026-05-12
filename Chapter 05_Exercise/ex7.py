# ex7.py

def func(a, b):
	if b == 0:
		return 0
	if b == 1:
		return a
	return a + func(a, b-1)

if __name__ == '__main__':
	print(f"{func(3, 8)} ",end='')
	print(f"{func(3, 0)} ",end='')
	print(func(0, 3))
