# ex22.py : Write a program to display intersection of two lists, i.e. it contains only the elements which are common to both the lists.

def intersection_lists(lst1, lst2):
	for i in range(len(lst1)):
		for j in range(len(lst2)):
			if lst1[i] == lst2[j]:
				print(f"{lst1[i]} ",end='')
				break
	print()
	
if __name__ == '__main__':
	lst1 = [10, 20, 30, 40, 50, 60]
	lst2 = [10, 15, 30, 35, 50, 60]

	print("List 1 :")
	print(lst1)
	
	print("List 2 :")
	print(lst2)

	print("Intersection of List 1 and List 2 is :")
	intersection_lists(lst1,lst2)
