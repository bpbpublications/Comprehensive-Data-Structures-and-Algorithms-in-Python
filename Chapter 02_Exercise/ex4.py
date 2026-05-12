# ex4.py : Program to reverse only first k elements of a list.

lst = [95,67,32,35,44,65,59,17,20,37]
k = 5

print("The list is :")
print(lst)

i=0
j=k-1
while i<j:
	lst[i],lst[j] = lst[j],lst[i]
	i = i+1
	j = j-1

print(f"After reverse of first {k} elements, the list is :")
print(lst)
