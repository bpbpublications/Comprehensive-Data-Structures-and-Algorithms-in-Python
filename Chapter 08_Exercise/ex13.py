# ex13.py : Modify the insertion sort algorithm to use binary search instead of linear search.

def insertion_sort(lst, n):
	for i in range(1,n):
		k = lst[i] # k is to be inserted at proper place
		low = 0
		up = i-1
		while low <= up:
			mid = (low+up)//2
			if k >= lst[mid]:
				low = mid+1	
			elif k < lst[mid]:
				up = mid-1
		
		j = i-1
		while j>=low:
			lst[j+1] = lst[j]
			j -= 1
		lst[j+1] = k

if __name__ == '__main__':
	data_list = [82, 42, 49, 8, 25, 52, 36, 93, 59, 15]

	print("Unsorted list is :"); 
	print(data_list)

	insertion_sort(data_list,len(data_list))
	
	print("Sorted list is :"); 
	print(data_list)
