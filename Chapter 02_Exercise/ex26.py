# ex26.py : Write a program to find all two list elements whose sum is equal to k.

lst = [5,15,10,25,30,35,20,40,50,45]
k = 45

print("The list is :")
print(lst)

for i in range(len(lst)-1):
	for j in range(i+1,len(lst)):
		if lst[j] == k-lst[i]:
			print(f"lst[{i}]( {lst[i]} ) + lst[{j}]( {lst[j]}) = {k}")
