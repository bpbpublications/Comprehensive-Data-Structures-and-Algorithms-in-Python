# ex45.py : Write a function to print pyramids of numbers.

def pyramid1(n):
	if n==0:
		return
	else:
		pyramid1(n-1)
		for i in range(1,n+1):
			print(f"{i} ",end='')
		print()

def pyramid2(n):
	if n==0:
		return
	else:
		for i in range(1,n+1):
			print(f"{i} ",end='')
		print()
		pyramid2(n-1)

def pyramid3(n):
	if n==0:
		return
	else:
		for i in range(n,0,-1):
			print(f"{i} ",end='')
		print()
		pyramid3(n-1)

if __name__ == '__main__':
	pyramid1(4)
	print()
	pyramid2(4)
	print()
	pyramid3(4)
