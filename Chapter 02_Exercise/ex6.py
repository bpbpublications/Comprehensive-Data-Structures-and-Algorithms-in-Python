# ex6.py : Program to remove duplicate elements from an unsorted list.

lst = [10,5,20,10,30,5,20,35,5,45]
n = len(lst)

print("The list is :");
print(lst)

for i in range(n):
	j=i+1
	while j<n:
		if lst[i]==lst[j]: # Duplicate found
			n = n-1
			for k in range(j,n):
				lst[k] = lst[k+1]
		else:
			j = j+1	# Continue comparing

print("After removing duplicates, the list is :");
for i in range(n):
	print(f"{lst[i]} ",end='')
print()
