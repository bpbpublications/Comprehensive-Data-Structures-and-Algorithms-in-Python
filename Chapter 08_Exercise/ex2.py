# ex2.py : Write a recursive program for sorting a list through selection sort.

def _selection_sort(lst, start, end):
	if start >= end:
		return
  
	min = start
	for j in range(start+1,end+1):
		if lst[min] > lst[j]:
			min = j

	lst[start],lst[min] = lst[min],lst[start]

	_selection_sort(lst, start+1, end)

def selection_sort(lst):
	_selection_sort(lst, 0, len(lst)-1)

if __name__ == '__main__':
	data_list = [82, 42, 49, 8, 25, 52, 36, 93, 59, 15]

	print("Unsorted list is :"); 
	print(data_list)

	selection_sort(data_list);
	
	print("Sorted list is :"); 
	print(data_list)
