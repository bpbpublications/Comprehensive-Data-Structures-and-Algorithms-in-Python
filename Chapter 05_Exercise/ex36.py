# ex36.py : Write a recursive function to replace each occurrence of a character by another character in a string.

def _replace_char_in_str(s, a, b, i):
	if len(s) == i:
		return s

	if s[i] == a:
		s = s[:i] + b + s[i+1:]

	return _replace_char_in_str(s,a,b,i+1)

def replace_char_in_str(s, a, b):
	return _replace_char_in_str(s,a,b,0)

if __name__ == '__main__':
	s = "This is recursion"

	print(f"String is {s}")
	a = 'i'
	b = 'e'

	print(f"After replacing {a} with {b}, the string is : {replace_char_in_str(s, a, b)}")
