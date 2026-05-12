# ex25.py : Write a program to find if left side sum of list elements are equal to the right side sum of list elements.

lst = [9,4,3,1,5,6,2,8,7,11]

print("The list is :")
print(lst)

left_sum = 0
right_sum = 0

for i in range(len(lst)):
	right_sum += lst[i]

for i in range(len(lst)):
	left_sum += lst[i]
	right_sum -= lst[i]
	
	if left_sum == right_sum:
		break

if left_sum == right_sum:
	print(f"Sum of arr[0..{i}] = Sum of arr[{i+1}..{len(lst)-1}]")
else:
	print("No where in list sum of left side elements are equal to sum of right side elements.")
