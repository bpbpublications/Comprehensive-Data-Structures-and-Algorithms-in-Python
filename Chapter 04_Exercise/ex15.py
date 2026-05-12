# ex15.py : Write a program to convert a decimal number to binary using a stack.

def decimal_to_binary(num):
	st = []

	while num!=0:
		rem = num%2
		st.append(rem)
		num //= 2

	result = 0
	while len(st) != 0:
		result = result*10 + st.pop()

	return result;

if __name__ == '__main__':
	num = 10
	print(f"Decimal Number : {num}, Binary is {decimal_to_binary(num)}")
