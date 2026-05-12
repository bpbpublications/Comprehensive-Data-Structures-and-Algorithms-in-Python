# ex19.py : Write a recursive function to count all the prime numbers between numbers a and b (both inclusive).

def is_prime(n):
	if n < 2:
		return False

	i = 2
	while i<=(n//2):
		if n%i == 0:
			return False
		i += 1

	return True

def count_primes(a, b):
	if a > b:
		return 0
	if is_prime(b):
		print(f"{b} ",end='')
		return 1 + count_primes(a,b-1)
	else:
		return count_primes(a,b-1)

if __name__ == '__main__':
	a = 1
	b = 20
	print(f"\nTotal prime numbers between {a} and {b} is : {count_primes(a,b)}")
