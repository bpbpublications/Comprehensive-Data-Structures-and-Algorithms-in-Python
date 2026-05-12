# p3.py : Program to reverse the elements of a list.

lst = [1,2,3,4,5,6,7,8,9,10]

print("The list is :")
print(lst)

i = 0
j = len(lst)-1
while i<j:
	lst[i], lst[j] = lst[j], lst[i]
	i += 1
	j -= 1

print("After reversing, the list is :")
print(lst)
