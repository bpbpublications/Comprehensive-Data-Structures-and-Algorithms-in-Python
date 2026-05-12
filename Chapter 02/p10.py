# p10.py : Program to rotate a list left by 1 element.

lst = [10,20,30,40,50]

print("The list is :")
print(lst)

temp = lst[0];
for i in range(1,len(lst)):
	lst[i-1] = lst[i]
lst[len(lst)-1] = temp

print("After left rotation, the list is :")
print(lst)
