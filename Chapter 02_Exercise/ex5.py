# ex5.py : Program to check whether all the elements of a list are distinct.

lst = [10,5,20,15,30,25,40,35,50,45]
duplicate_found = False

print("The list is :")
print(lst)

for i in range(len(lst)):
	for j in range(i+1,len(lst)):
		if lst[i] == lst[j]:
			duplicate_found = True	

if duplicate_found:
	print("All the elements of list are not distinct.")
else:
	print("All the elements of list are distinct.")
