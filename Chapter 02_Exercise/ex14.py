# ex14.py : Program to find out whether a square matrix is symmetric or not.

def is_symmetric(mat, n):
	for i in range(n):
		for j in range(n):
			if mat[i][j] is not mat[j][i]:
				return False

	return True

if __name__ == '__main__':
	mat = [ [1,8,5], [8,3,9], [5,9,4] ]
	
	row = len(mat)
	col = len(mat[0])

	print("The matrix is :")
	for i in range(row):
		for j in range(col):
			print(f"{mat[i][j]:5d}",end='')
		print()
	print()

	if is_symmetric(mat,row):
		print("Matrix is symmetric")
	else:
		print("Matrix is not symmetric")
