# p6.py : Program to display the matrix.

mat = [ [1,2,3,4], [5,6,7,8], [9,10,11,12] ]

row = len(mat)
col = len(mat[0])

print("The matrix is :")
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()
