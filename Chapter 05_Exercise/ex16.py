# ex16.py

def func(lst, low, high):
	if low == high:
		return lst[low]
	mid = (low+high)//2
	left = func(lst, low, mid)
	right = func(lst, mid+1, high)
	if left < right:
		return left
	else:
		return right

if __name__ == '__main__':
	lst = [3,4,2,11,8,10]
	print(func(lst, 0, 5))
