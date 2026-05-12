# ex15.py

def func(lst, size):
	if size == 1:
		return lst[0]
	m = func(lst, size-1)
	if lst[size-1] < m:
		return lst[size-1]
	else:
		return m

if __name__ == '__main__':
	lst = [2,3,1,4,6,34]
	print(func(lst, len(lst)))
