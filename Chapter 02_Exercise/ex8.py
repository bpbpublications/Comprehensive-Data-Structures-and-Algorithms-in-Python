# ex8.py : Program to find the most frequent element in a sorted list.

lst = [5,5,10,15,15,15,30,35,35,50]

print("The array is :")
print(lst)

max_times = 0
mf_element = lst[0]

i=0
while i <= len(lst)-1:
		element = lst[i]
		count = 0;	
		while i<len(lst) and lst[i]==element:
			count = count+1
			i = i+1

		if count > max_times:
			mf_element = element
			max_times = count

print(f"{mf_element} occurs {max_times} times.")
