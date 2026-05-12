# ex27.py : Write a recursive function that reverses an integer.

def _reverse(n, num):
	if n == 0:
		return num

	num = num * 10 + n%10 ;
	return _reverse(n//10, num)

def reverse(n):
	return _reverse(n, 0)

if __name__ == '__main__':
	num = 5678
	print(f"Reverse of {num} is : {reverse(num)}")
