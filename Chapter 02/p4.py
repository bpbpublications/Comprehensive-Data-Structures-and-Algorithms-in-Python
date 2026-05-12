# p4.py : Program to pass list elements to a function.

def check_even_odd(num):

	if num%2 == 0:
		print(f"{num} is even")
	else:
		print(f"{num} is odd")
	
if __name__ == '__main__':
	lst = [1,2,3,4,5,6,7,8,9,10]

	for num in lst:
		check_even_odd(num)
