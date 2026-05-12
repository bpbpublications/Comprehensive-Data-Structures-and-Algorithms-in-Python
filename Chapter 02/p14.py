# p14.py : Program to print prime numbers using Sieve of Eratosthenes.

MAX_SIZE = 1000

lst = [0 for i in range(MAX_SIZE)]
n = 50

p = 2
while p*p <= n:
	i = 2
	while i*p <= n: # Cross out all multiples of p
		lst[i*p] = 1
		i += 1

	i = p+1
	while i <= n: # Find next uncrossed
		if lst[i] == 0:
			p = i
			break
		i += 1

# Print all uncrossed integers
i=2
while i <= n:
	if lst[i] == 0:
		print(f"{i} ", end='')
	i += 1
print()
