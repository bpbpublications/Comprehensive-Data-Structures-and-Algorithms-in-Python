# ex17.py : Write a recursive method to add list of n numbers.

def add_numbers(lst, n):
	if(n == 0):
		return 0
	else:
		return lst[n-1] + add_numbers(lst, n-1)

if __name__ == '__main__':
	lst = [1,2,3,4,5,6,7,8,9,10]

	print("List is :")
	print(lst)

	print(f"Sum of list numbers = {add_numbers(lst,len(lst))}")
