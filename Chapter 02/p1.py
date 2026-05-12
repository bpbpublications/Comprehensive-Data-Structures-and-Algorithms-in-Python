# p1.py : Program to display the list elements.

lst = [10, 20, 30, 40, 50]

# using print
print(lst)

# using for
for item in lst:
	print(f"{item} ", end='')
print()

# using while
i = 0
while i<5:
	print(f"{lst[i]} ", end='')
	i += 1
print()
