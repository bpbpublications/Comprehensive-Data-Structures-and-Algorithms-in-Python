# ex40.py : Write a recursive function to find whether a string is palindrome or not.

def _is_palindrome(s, i, j):
	if i > j:
		return True

	if s[i] != s[j]:
		return False

	return _is_palindrome(s,i+1,j-1)

def is_palindrome(s):
	return _is_palindrome(s,0,len(s)-1)

if __name__ == '__main__':
	s = "abcba"

	print(f"The string is : {s}")

	if is_palindrome(s):
		print("The string is a palindrome")
	else:
		print("The string is not a palindrome")
