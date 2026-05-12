# ex41.py : Write a recursive function to find whether a string is palindrome or not.
# Ignore the spaces, punctuations marks, uppercase and lowercase differences in string.

def _is_palindrome(s, i, j):
	if i > j:
		return True

	if s[i]==' ' or s[i]==',' or s[i]=='"' or s[i]=='.' or s[i]=='!' or s[i]=='-':
		return _is_palindrome(s,i+1,j)

	if s[j]==' ' or s[j]==',' or s[j]=='"' or s[j]=='.' or s[j]=='!' or s[j]=='-':
		return _is_palindrome(s,i,j-1)

	if s[i].upper() != s[j].upper():
		return False

	return _is_palindrome(s,i+1,j-1)

def is_palindrome(s):
	return _is_palindrome(s,0,len(s)-1)

if __name__ == '__main__':
	s = "A man, a plan, a canal - Panama!"

	print("The string is : " + s)

	if is_palindrome(s):
		print("The string is a palindrome")
	else:
		print("The string is not a palindrome")
