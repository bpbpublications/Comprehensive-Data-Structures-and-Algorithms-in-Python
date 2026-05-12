# ex23.py : Write a recursive function that finds the sum of all elements of a list by repeatedly partitioning it into two almost equal parts.

def sum(lst, low, high):
	if low == high:
		return lst[low]

	mid = (low+high)//2
	left = sum(lst,low,mid)
	right = sum(lst,mid+1,high)

	return left+right

if __name__ == '__main__':
	lst = [1,2,3,4,5,6,7,8,9,10]
	
	print("The list is :")
	print(lst)
	print(f"Sum = {sum(lst, 0, len(lst)-1)}")
