# ex24.py : Write a program to find the maximum sum of k elements sublist in a list.

lst = [5,3,2,4,1,7,10,9,6,8]
k = 3

print("The list is :")
print(lst)

max_sum = 0
current_sum = 0

for i in range(k):
	current_sum += lst[i]

max_sum = current_sum

i = 0
while i+k < len(lst):
	current_sum = current_sum-lst[i]+lst[i+k]
	if current_sum > max_sum:
		max_sum = current_sum
	i += 1

print(f"Maximum Sum = {max_sum}")
