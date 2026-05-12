# p9.py : Program for transpose of matrix.

mat1 = [ [3,2,1,5], [6,5,8,2], [9,3,4,1] ]

row = len(mat1)
col = len(mat1[0])

mat2 = [[None for j in range(row)] for i in range(col)]

print("The matrix is :")
for i in range(row):
	for j in range(col):
		print(f"{mat1[i][j]:5d}", end='')
	print()
print()

# Transpose
for i in range(col):
	for j in range(row):
		mat2[i][j] = mat1[j][i]

print("Transpose of matrix is :")
for i in range(col):
	for j in range(row):
		print(f"{mat2[i][j]:5d}", end='')
	print()
print()
