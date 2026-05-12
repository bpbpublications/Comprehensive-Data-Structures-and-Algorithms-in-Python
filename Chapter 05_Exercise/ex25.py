# ex25.py : Write a recursive function to find whether the elements of a list are in strict ascending order or not.

def is_ascending(lst, i, n):
	if n==1:
		return True
	
	if lst[i] >= lst[i+1]:
		return False
	
	return is_ascending(lst, i+1, n-1)

if __name__ == '__main__':
	lst = [1,2,3,4,5,6,7,8,9,10]
	
	print("The list is :")
	print(lst)

	if is_ascending(lst, 0, len(lst)):
		print("List elements are in strict ascending order.")
	else:
		print("List elements are not in strict ascending order.")
