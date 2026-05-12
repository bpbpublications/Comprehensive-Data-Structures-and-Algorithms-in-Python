# ex5.py

def func1(a, b):
	if a > b:
		return
	print(f"{b} ",end='')
	func1(a, b-1)

def func2(a, b):
	if a > b:
		return
	func2(a, b-1)
	print(f"{b} ",end='')

if __name__ == '__main__':
	func1(10, 18)
	print()
	func2(10, 18)
	print()
