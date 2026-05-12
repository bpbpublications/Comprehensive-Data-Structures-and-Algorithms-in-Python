# ex22.py : Write a recursive function to find the sum of all even numbers in a list.

def sum_even(lst, n):
	if n == 0:
		return 0
	
	if lst[n-1]%2 == 0:
		return lst[n-1] + sum_even(lst, n-1)

	return sum_even(lst, n-1)

if __name__ == '__main__':
	lst = [1,2,3,4,5,6,7,8,9,10]
	
	print("The list is :")
	print(lst)

	print(f"Sum of even numbers = {sum_even(lst, len(lst))}")
