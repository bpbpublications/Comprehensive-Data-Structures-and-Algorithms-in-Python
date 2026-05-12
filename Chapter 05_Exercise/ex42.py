# ex42.py : Write a function to convert a positive integer to string.

def _number_to_string(s, n):
	if n==0:
		return s

	return _number_to_string(chr(n%10+ord('0'))+s,n//10)

def number_to_string(n):
	s = ""
	return _number_to_string(s,n)

if __name__ == '__main__':
	num = 12340
	print(f"{num} in string : {number_to_string(num)}")
