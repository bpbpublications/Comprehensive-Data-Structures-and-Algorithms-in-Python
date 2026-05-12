# p15.py : Program to print a square matrix spirally.

lst = [
	[95,67,32,35,44,65],
	[12,11,16,93,29,59],
	[82,13,21,31,27,17],
	[24,18,28,15,33,20],
	[39,30,26,23,34,37],
	[19,38,52,14,36,22]
]

n = len(lst)

print("The square matrix is :")
for i in range(n):
	for j in range(n):
		print(f"{lst[i][j]:5d}",end='')
	print()

print("\nPrinting the square matrix spirally :")

start = 0
end = n-1
while start <= end:
	i = start
	while i <= end:
		print(f"{lst[start][i]} ", end='')
		i += 1

	i = start+1
	while i <= end:
		print(f"{lst[i][end]} ", end='')
		i += 1
	
	i = end-1
	while i >= start:
		print(f"{lst[end][i]} ", end='')
		i -= 1
	
	i = end-1
	while i >= start+1:
		print(f"{lst[i][start]} ", end='')
		i -= 1

	start += 1
	end -= 1

print()
