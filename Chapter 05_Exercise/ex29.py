# ex29.py : Write a recursive function to find quotient when a positive integer a is divided by positive integer b.

def get_quotient(a, b):
	if a<b:
		return 0
	else:
		return 1+get_quotient(a-b, b)

if __name__ == '__main__':
	a = 27
	b = 5

	print(f"Quotient of {a}/{b} = {get_quotient(a,b)}")
