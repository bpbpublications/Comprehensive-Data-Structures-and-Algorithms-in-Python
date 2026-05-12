# ex19.py : Program to find the kth smallest element in a list.

lst = [5,15,10,25,30,35,20,40,50,45]
k = 5

print("The list is :");
print(lst)

for i in range(k): # Selection sort upto k only
	min = i
	for j in range(i+1,len(lst)):
		if lst[min] > lst[j]:
			min = j

	if i is not min:
		lst[i],lst[min] = lst[min],lst[i]

print(f"{k}th smallest element is : {lst[k-1]}")

