# ex8.py

def count(n):
	if n == 0: 
		return 0
	else:
		return 1 + count(n//10)

if __name__ == '__main__':
	print(count(17243))
