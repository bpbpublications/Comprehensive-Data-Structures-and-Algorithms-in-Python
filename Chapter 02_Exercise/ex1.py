# ex1.py : Program to exchange adjacent elements of a list.

lst = [40, 20, 50, 60, 30, 10, 90, 97, 70, 80]

print("The list is :")
print(lst)

i = 0
while i < len(lst):
	(lst[i],lst[i+1]) = (lst[i+1],lst[i])
	i = i+2

print("After exchanging adjacent elements, the list is :");
print(lst)
