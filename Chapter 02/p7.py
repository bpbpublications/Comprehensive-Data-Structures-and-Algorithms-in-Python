# p7.py : Program for addition of two matrices.

mat1 = [ [1,2,8,4], [5,6,7,8], [3,2,1,4] ]
mat2 = [ [2,5,4,2], [1,5,2,6], [9,4,7,2] ]

row = len(mat1)
col = len(mat1[0])

mat3 = [[None for j in range(col)] for i in range(row)]

# Addition of matrices
for i in range(row):
	for j in range(col):
		mat3[i][j] = mat1[i][j]+mat2[i][j]

print("Matrix 1 :")
for i in range(row):
	for j in range(col):
		print(f"{mat1[i][j]:5d}",end='')
	print()
print()

print("Matrix 2 :")
for i in range(row):
	for j in range(col):
		print(f"{mat2[i][j]:5d}",end='')
	print()
print()

print("The resultant Matrix 3 :")
for i in range(row):
	for j in range(col):
		print(f"{mat3[i][j]:5d}",end='')
	print()
print()
