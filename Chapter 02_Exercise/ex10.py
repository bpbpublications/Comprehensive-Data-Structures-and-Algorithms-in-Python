# ex10.py : Program to interchange first and last rows of a matrix.

mat = [
	[1,2,3,4],
	[5,6,7,8],
	[9,10,11,12],
	[13,14,15,16]
]

row = len(mat)
col = len(mat[0])

print("The matrix is :")
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()

# Interchange first and last row
for i in range(col):
	mat[0][i],mat[row-1][i] = mat[row-1][i],mat[0][i]

print("After interchanging first and last row, the matrix is :");
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()
