# ex21.py : Program to rotate left a list by k elements.

# Solution 1 : rotate a list by 1 element k times
def rotate1(lst, k):
	for i in range(k):
		temp = lst[0]
		for j in range(1,len(lst)):
			lst[j-1] = lst[j]
		lst[len(lst)-1] = temp

def reverse(lst, start, end):
	i = start
	j = end
	while i<j:
		lst[i], lst[j] = lst[j], lst[i]
		i += 1
		j -= 1

# Solution 2 : rotate left by k using reverse
def rotate2(lst, k):
	reverse(lst, 0, k-1)
	reverse(lst, k, len(lst)-1)
	reverse(lst, 0, len(lst)-1)

if __name__ == '__main__':
	lst = [5,10,15,20,25,30,35,40,45,50]
	k = 5

	print("The list is :")
	print(lst)

	rotate1(lst,k)

	print(f"After left rotation {k} elements, the list is :")
	print(lst)

	rotate2(lst,k)

	print(f"Again after left rotation {k} elements, the list is :")
	print(lst)
