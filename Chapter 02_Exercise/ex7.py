# ex7.py : Program to remove duplicate elements from a sorted list.

lst = [5,10,15,15,15,30,35,35,45,50]
n = len(lst)

print(lst)
i=0
while i<n:
	if lst[i]==lst[i+1]:
		k=i+1
		while k<n and lst[k]==lst[k+1]:
			k = k+1
		if k==n:
			k=k-1
		# Duplicates of lst[i] start at i+1 and end at k
		ndup = k-i	# Number of duplicates of lst[i]
		for k in range(i+1,n):
			if k+ndup < n:
				lst[k] = lst[k+ndup]
		n=n-ndup
	i = i+1
print("After removing duplicates, the list is :");
for i in range(n):
	print(f"{lst[i]} ",end='')
print()
