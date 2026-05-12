# ex21.py : Write a recursive function that finds whether a number is perfect or not.

def divisors_sum(num, x):
	if x == 1:
		print(x)
		return 1

	if num%x == 0: # if x is a proper divisor
		print(f"{x} ")
		return x + divisors_sum(num,x-1)
	else:
		return divisors_sum(num,x-1)

if __name__ == '__main__':
	num = 28

	if divisors_sum(num, num//2) == num:
		print(f"{num} is a perfect number")
	else:
		print(f"{num} is not a perfect number")
