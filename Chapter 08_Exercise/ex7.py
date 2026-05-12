# ex7.py : Modify the bubble sort given in chapter so that in each pass the sorting is done in both directions.

def bubble_sort(lst, n):
	for i in range(n-1):
		xchanges = 0
		for j in range(n-1-i):
			if lst[j] > lst[j+1]:
				lst[j],lst[j+1] = lst[j+1],lst[j]
				xchanges += 1

		if xchanges == 0: # If list is sorted
			break
		
		xchanges = 0
		for j in range(n-1-i,i,-1):
			if lst[j] < lst[j-1]:
				lst[j],lst[j-1] = lst[j-1],lst[j]
				xchanges += 1

		if xchanges == 0: # If list is sorted
			break
	
		for k in range(n):
			print(f"{lst[k]} ",end='')
		print()

if __name__ == '__main__':
	data_list = [40, 20, 50, 60, 30, 10, 90, 97, 70, 80]

	print("Unsorted list is :")
	print(data_list)

	bubble_sort(data_list,len(data_list))

	print("Sorted list is :")
	print(data_list)
