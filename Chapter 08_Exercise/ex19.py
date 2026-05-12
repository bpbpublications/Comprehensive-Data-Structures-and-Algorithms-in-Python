# ex19.py : Program to partition an array such that all the even numbers are on the left side of array and odd numbers on the right side.

def partition(lst, n):
	i = 0
	j = n-1
	while i < j:
		while lst[i]%2==0 and i<j: # move right
			i += 1
		while lst[j]%2!=0 and i<j: # move left
			j -= 1
		if i < j:
			lst[i],lst[j] = lst[j],lst[i]
			i += 1
			j -= 1

if __name__ == '__main__':
	data_list = [1,2,3,4,5,6,7,8,9,10]
	
	print("The list is :")
	print(data_list)

	partition(data_list,len(data_list))

	print("After movement, the list is :")
	print(data_list)
