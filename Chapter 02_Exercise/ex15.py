# ex15.py : Program to find the sum of rows and columns of a nested list and store the sums in the same list.

mat = [ 
	[1,2,2,1,4,0],
	[5,4,3,2,5,0],
	[6,3,2,1,4,0],
	[3,5,4,2,3,0],
	[0,0,0,0,0,0]
]

row = len(mat)-1
col = len(mat[0])-1

print("The matrix is :")
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()

for i in range(row):
	mat[i][col] = 0
	for j in range(col):
		mat[i][col] += mat[i][j]

for i in range(col+1):
	mat[row][i] = 0
	for j in range(row):
		mat[row][i] += mat[j][i]

print("After sum of rows and columns, the matrix is :")
for i in range(row+1):
	for j in range(col+1):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()
