# ex28.py : Write a recursive function to find remainder when a positive integer a is divided by positive integer b.

def get_remainder(a, b):
	if a<b:
		return a
	else:
		return get_remainder(a-b, b)

if __name__ == '__main__':
	a = 24
	b = 5

	print(f"Remainder of {a}/{b} = {get_remainder(a,b)}")
