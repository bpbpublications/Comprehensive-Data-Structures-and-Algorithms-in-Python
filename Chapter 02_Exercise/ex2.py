# ex2.py : Program to find the difference of the largest and smallest elements of an list.

lst = [2,5,4,1,8,9,11,6,3,7]

smallest = largest = lst[0]

for i in range(1,len(lst)):
	if lst[i] < smallest:
		smallest = lst[i]
	if lst[i] > largest:
		largest = lst[i]

print(f"Difference of largest {largest} and smallest {smallest} is : {largest-smallest}")
