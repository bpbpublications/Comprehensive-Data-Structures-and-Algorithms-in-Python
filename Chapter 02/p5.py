# p5.py : Program to understand the effect of passing a list to a function.

def sum_of_square(val):
	sum = 0
	i = 0
	while i<6:
		val[i] = val[i]*val[i]
		sum += val[i]
		i += 1

	print(f"Sum of square = {sum}")

if __name__ == '__main__':
	lst = [1,2,3,4,5,6]

	print("The list is :")
	print(lst)
	
	sum_of_square(lst)

	print("Now the list is :")
	print(lst)
