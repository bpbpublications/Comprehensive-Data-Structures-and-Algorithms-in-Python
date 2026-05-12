# ex1.py

def func1(a, b):
	if a > b:
		return 0
	return b + func1(a, b-1)

def func2(a, b):
	if a > b:
		return 0
	return a + func2(a+1, b)

if __name__ == '__main__':
	print(f"{func1(3, 8)} {func2(3, 8)}")
