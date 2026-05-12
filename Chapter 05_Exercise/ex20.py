# ex20.py : Write a recursive function that displays all the proper divisors of a number and returns their sum.

def divisors_and_sum(num, x):
	if x==1:
		print(x)
		return 1

	if num%x==0: # if x is a proper divisor
		print(f"{x} ",end='')
		return x + divisors_and_sum(num,x-1)
	else:
		return divisors_and_sum(num,x-1)

if __name__ == '__main__':
	num = 24
	print(f"Sum of divisors of {num} = {divisors_and_sum(num,num//2)}")
