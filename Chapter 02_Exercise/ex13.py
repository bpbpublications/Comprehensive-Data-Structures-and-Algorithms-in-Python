# ex13.py : program to reverse the columns of a matrix.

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
k = col-1
while i<k:
	for j in range(row):
		mat[j][i],mat[j][k] = mat[j][k],mat[j][i]
	i = i+1
	k = k-1

print("After reversing columns, the matrix is :");
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()
