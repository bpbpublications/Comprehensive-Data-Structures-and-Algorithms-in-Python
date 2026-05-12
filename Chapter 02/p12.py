# p12.py : Program for Pascal's triangle.

MAX_SIZE = 30

lst = [[None for j in range(MAX_SIZE)] for i in range(MAX_SIZE)]
n = 7 # Number of lines for triangle

for i in range(n):
	j = 0
	while j <= i:
		if j==0 or i==j:
			lst[i][j] = 1
		else:
			lst[i][j] = lst[i-1][j-1]+lst[i-1][j]
		j += 1

print("Pascal triangle :")
for i in range(n):
	j = 0
	while j <= i:
		print(f"{lst[i][j]:5d}",end='')
		j += 1
	print()
