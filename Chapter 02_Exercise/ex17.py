# ex17.py : program to print Spiral Matrix.

n = 5
mat = [[None for j in range(n)] for i in range(n)]

num = 1
start = 0
end = n-1
while start<=end:
	i=start
	while i<=end:
		mat[start][i] = num
		num += 1		
		i += 1
		
	i = start+1
	while i<=end:
		mat[i][end] = num
		num += 1
		i += 1
	
	i = end-1
	while i>=start:
		mat[end][i] = num
		num += 1		
		i -= 1
	
	i = end-1
	while i>=start+1:
		mat[i][start] = num
		num += 1		
		i -= 1

	start += 1
	end -= 1

print(f"The spiral matrix for {n} is:")
for i in range(n):
	for j in range(n):
		print(f"{mat[i][j]:5d}",end='')
	print()
print()
