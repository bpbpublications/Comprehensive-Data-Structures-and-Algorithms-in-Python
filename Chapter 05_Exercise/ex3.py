# ex3.py

def func(a):
	if a == 10:
		return a
	return a + func(a+1)

def func1(a):
	if a == 0:
		return a
	return a + func1(a+1)

if __name__ == '__main__':
	print(func(6))
	print(func1(6))
