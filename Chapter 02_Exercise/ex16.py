# ex16.py : Program to print a rectangular matrix spirally.

mat = [
	[95,67,32,35,44,65],
	[12,11,16,93,29,59],
	[82,13,21,31,27,17],
	[24,18,28,15,33,20],
	[39,30,26,23,34,37]
]

row = len(mat)
col = len(mat[0])

print("The matrix is :")
for i in range(row):
	for j in range(col):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()

print("\nPrinting the rectangular matrix spirally :")

r_start = 0
c_start = 0
r_end = row-1
c_end = col-1

while r_start<=r_end and c_start<=c_end:
	k = c_start
	while k<=c_end:
		print(f"{mat[r_start][k]} ",end='')
		k += 1

	k = r_start+1
	while k<=r_end:
		print(f"{mat[k][c_end]} ",end='')
		k += 1

	if r_start<r_end:
		k = c_end-1
		while k>=c_start:
			print(f"{mat[r_end][k]} ",end='')
			k -= 1

	if c_start<c_end:
		k = r_end-1
		while k>=r_start+1:
			print(f"{mat[k][c_start]} ",end='')
			k -= 1
			
	r_start += 1
	c_start += 1
	r_end -= 1
	c_end -= 1

print()
