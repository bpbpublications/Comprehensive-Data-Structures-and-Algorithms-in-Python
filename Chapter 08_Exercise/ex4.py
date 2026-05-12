# ex4.py : Modify the selection sort program given in the chapter so that in each pass the larger element moves towards the end.

def selection_sort(lst, n):
	for i in range(n-1, 0, -1):
		# Find the index of largest element
		max = i
		
		for j in range(i-1,-1,-1):
			if lst[max] < lst[j]:
				max = j

		if i != max:
			lst[i], lst[max] = lst[max], lst[i]

		for k in range(n):
			print(f"{lst[k]} ",end='')
		print()

if __name__ == '__main__':
	data_list = [82, 42, 49, 8, 25, 52, 36, 93, 59, 15]

	print("Unsorted list is :")
	print(data_list)

	selection_sort(data_list,len(data_list))

	print("Sorted list is :")
	print(data_list)
