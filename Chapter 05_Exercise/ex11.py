# ex11.py

def func(lst, size):
	if size == 0:
		return 0
	elif lst[size-1]%2 == 0:
		return 1 + func(lst, size-1)
	else:
		return func(lst, size-1)

if __name__ == '__main__':
	lst = [1,2,3,4,8,10]
	print(func(lst, len(lst)))
