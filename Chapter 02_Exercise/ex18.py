# ex18.py : Write a program to rotate a matrix 90 degree in a clockwise direction.

mat = [ [1,2,3], [4,5,6], [7,8,9] ]

row = len(mat)
col = len(mat[0])

print("The matrix is :")
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()

# Transpose the matrix
for i in range(col):
	for j in range(i):
		mat[i][j],mat[j][i] = mat[j][i],mat[i][j]

# Reverse the columns
i = 0
k = col-1
while i<k:
	for j in range(row):
		mat[j][i],mat[j][k] = mat[j][k],mat[j][i]

	i += 1
	k -= 1

print("After rotating the matrix 90 degree clockwise :");
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()
