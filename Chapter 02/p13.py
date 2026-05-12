# p13.py : Program for magic matrix.

MAX_SIZE = 30

lst = [[None for j in range(MAX_SIZE)] for i in range(MAX_SIZE)]
n = 7

i = n-1
j = (n-1)//2

num = 1
while num <= n*n:
	lst[i][j] = num
	i += 1 # move down
	j -= 1 # move left

	if num%n == 0:
		i -= 2 # one above the previous row
		j += 1 # back to the previous column
	elif i == n:
		i = 0 # go to topmost row
	elif j == -1:
		j = n-1 # go to rightmost column
	
	num += 1

print("Magic matrix :")

for i in range(n):
	for j in range(n):
		print(f"{lst[i][j]:5d}",end='')
	print()
