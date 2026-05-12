# ex9.py : Program to find an element in a matrix, where the matrix is sorted row-wise and column-wise.

mat = [ [1,2,3], [4,5,6], [7,8,9] ]
search_item = 8

row = len(mat)
col = len(mat[0])

print("The matrix is :")
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()

i = 0
j = col-1
while i<=col-1 and j>=0:
	if mat[i][j] == search_item:
		print(f"{search_item} found at row : {i}, column : {j}")
		break

	if mat[i][j] < search_item:
		i = i+1
	else:
		j = j-1
