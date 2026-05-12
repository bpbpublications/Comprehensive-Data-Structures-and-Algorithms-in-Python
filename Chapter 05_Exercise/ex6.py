# ex6.py

def func1(a, b):
	if a > b:
		return
	print(f"{a} ",end='')
	func1(a+1, b)

def func2(a, b):
	if a > b:
		return
	func2(a+1, b)
	print(f"{a} ",end='')

if __name__ == '__main__':
	func1(10, 18)
	print()
	func2(10, 18)
	print()
