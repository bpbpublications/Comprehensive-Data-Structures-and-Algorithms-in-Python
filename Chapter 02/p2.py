# p2.py : Program to find the smallest and largest number in a list.

lst = [2,5,4,1,8,9,11,6,3,7]

small = large = lst[0]

i = 1
while i<len(lst):
	if lst[i] < small:
		small = lst[i]
	if lst[i] > large:
		large = lst[i]
	i += 1

print(f"Smallest = {small}, Largest = {large}")
