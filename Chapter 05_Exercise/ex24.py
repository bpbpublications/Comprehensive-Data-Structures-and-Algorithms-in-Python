# ex24.py : Write a recursive function to reverse the elements of a list.

def reverse(lst, low, high):
	if low >= high:
		return

	lst[low],lst[high] = lst[high],lst[low]

	reverse(lst, low+1, high-1)

if __name__ == '__main__':
	lst = [1,2,3,4,5,6,7,8,9,10]
	n = 10
	
	print("The list is :");
	print(lst)

	reverse(lst, 0, n-1)

	print("After reverse, the list is :")
	print(lst)
