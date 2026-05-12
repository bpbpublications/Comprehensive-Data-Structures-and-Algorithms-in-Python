# ex3.py : Program to find the largest and second largest elements of a list.

lst = [2,5,4,1,8,9,11,6,3,7]

largest = second_largest = lst[0]

for i in range(1,len(lst)):
	if lst[i] > largest:
		second_largest = largest
		largest = lst[i]

print(f"Largest : {largest}, second largest : {second_largest}")
