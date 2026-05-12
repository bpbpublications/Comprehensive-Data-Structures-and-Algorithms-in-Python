# ex16.py : Write a program to print all the prime factors of a number in descending order using a stack.

def prime_factors(num):
	st = []

	i = 2
	while num!=1:
		while num%i == 0:
			st.append(i)
			num = num//i
		i += 1
		
	while len(st) != 0:
		print(f"{st.pop()} ",end='')
	print()

if __name__ == '__main__':
	num = 60

	print(f"Prime factors of {num} are :")
	prime_factors(num)
