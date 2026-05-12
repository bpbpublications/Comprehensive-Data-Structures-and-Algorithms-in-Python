# p8.py : Program for multiplication of two matrices.

mat1 = [ [2,1,4,3], [5,2,7,1], [3,1,4,2] ]
mat2 = [ [1,2], [3,4], [2,5], [6,2] ]

row1 = len(mat1)
col1 = len(mat1[0])
row2 = col1
col2 = len(mat2[0])

mat3 = [[None for j in range(col2)] for i in range(row1)]

# Multiplication of matrices
for i in range(row1):
	for j in range(col2):
		mat3[i][j] = 0
		for k in range(col1):
			mat3[i][j] += mat1[i][k]*mat2[k][j]

print("Matrix 1 :")
for i in range(row1):
	for j in range(col1):
		print(f"{mat1[i][j]:5d}",end='')
	print()
print()

print("Matrix 2 :")
for i in range(row2):
	for j in range(col2):
		print(f"{mat2[i][j]:5d}",end='')
	print()
print()

print("The resultant Matrix 3 :")
for i in range(row1):
	for j in range(col2):
		print(f"{mat3[i][j]:5d}",end='')
	print()
print()
