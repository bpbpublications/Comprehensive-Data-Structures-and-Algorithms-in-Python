# p11.py : Program to place the biggest element at the last position.
# Count the total number of exchanges done.

lst = [40, 20, 50, 60, 30, 10, 90, 97, 70, 80]
xchanges = 0

print("The list is :")
print(lst)

for i in range(len(lst)-1):
	if lst[i] > lst[i+1]:
		lst[i], lst[i+1] = lst[i+1], lst[i]
		xchanges += 1

print("After exchanges, the list is :")
print(lst)

print(f"Total number of exchanges = {xchanges}")
