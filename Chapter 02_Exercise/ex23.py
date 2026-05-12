# ex23.py : Write a program to display union of two lists i.e. all elements of both lists and if an element is repeated in both lists, then display it only once.

def is_present(data, lst1):
	for i in range(len(lst1)):
		if lst1[i] == data:
			return True

	return False

def union_lists(lst1,lst2):
	for i in range(len(lst1)):
		print(f"{lst1[i]} ",end='')

	for i in range(len(lst2)):
		if not is_present(lst2[i], lst1):
			print(f"{lst2[i]} ",end='')
	print()

if __name__ == '__main__':
	lst1 = [10, 20, 30, 40, 50, 60]
	lst2 = [10, 15, 30, 35, 50, 60]

	print(lst1)
	print(lst2)

	print("Union of List 1 and List 2 is :")
	union_lists(lst1,lst2)
