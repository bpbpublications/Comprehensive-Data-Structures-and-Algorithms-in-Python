# ex14.py

def func1(n):
	if n == 0:
		return
	i = 1
	while i<=n:
		print("*",end='')
		i += 1
	print()
	func1(n-1)

def func2(n):
	if n == 0:
		return
	func2(n-1)
	i = 1
	while i<=n:
		print("*",end='')
		i += 1
	print()

if __name__ == '__main__':
	func1(4)
	print()
	func2(4)
