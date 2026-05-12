# ex20.py : program to reverse a portion of an list.

lst = [1,2,3,4,5,6,7,8,9,10]
start = 2
end = 6

print("The list is :")
print(lst)

i = start-1
j = end-1
while i<j:
	lst[i],lst[j] = lst[j],lst[i]
	i += 1
	j -= 1

print("After reversing, the list is :")
print(lst)
