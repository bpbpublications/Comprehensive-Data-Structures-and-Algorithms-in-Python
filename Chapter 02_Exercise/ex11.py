# ex11.py : Program to reverse the rows of a matrix.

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

i = 0
k = row-1
while i<k:
	for j in range(col):
		mat[i][j],mat[k][j] = mat[k][j],mat[i][j]
	i = i+1
	k = k-1

print("After reversing rows, the matrix is :");
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()
