# ex20.py : Write a program to sort the elements of a matrix (i) Row-wise (ii) Column-wise.

def sort_rowwise(mat):
	row = len(mat)
	col = len(mat[0])

	for k in range(row):
		# Bubble sort
		for i in range(col-1):
			xchanges = 0
			for j in range(col-1-i):
				if mat[k][j] > mat[k][j+1]:
					mat[k][j],mat[k][j+1] = mat[k][j+1],mat[k][j]
					xchanges += 1

			if xchanges==0: # If list is sorted
				break

def sort_columnwise(mat):
	row = len(mat)
	col = len(mat[0])
	
	for k in range(col):
		# Bubble sort
		for i in range(row-1):
			xchanges = 0
			for j in range(row-1-i):
				if mat[j][k] > mat[j+1][k]:
					mat[j][k],mat[j+1][k] = mat[j+1][k],mat[j][k]
					xchanges += 1

			if xchanges==0: # If list is sorted
				break

if __name__ == '__main__':
	mat1 = [ 
		[5,8,2,1],
		[3,6,9,4],
		[1,7,2,8],
		[8,3,5,7]
	]

	mat2 = [ 
		[5,8,2,1],
		[3,6,9,4],
		[1,7,2,8],
		[8,3,5,7]
	]

	row = len(mat1)
	col = len(mat1[0])
	
	print("The matrix 1 is :")
	for i in range(row):
		for j in range(col):
			print(f"{mat1[i][j]:5d}",end='')
		print()
	print()

	sort_rowwise(mat1)

	print("After sorting row-wise, the matrix 1 is :")
	for i in range(row):
		for j in range(col):
			print(f"{mat1[i][j]:5d}",end='')
		print()
	print()

	print("The matrix 2 is :");
	for i in range(row):
		for j in range(col):
			print(f"{mat2[i][j]:5d}",end='')
		print()
	print()

	sort_columnwise(mat2)

	print("After sorting column-wise, the matrix 2 is :")
	for i in range(row):
		for j in range(col):
			print(f"{mat2[i][j]:5d}",end='')
		print()
	print()
