# ex37.py : Write a recursive function to reverse a string.

def _reverse(s, i, j):
	if i > j:
		return s
	temp = s[i]
	s = s[:i] + s[j] + s[i+1:]
	s = s[:j] + temp + s[j+1:]

	return _reverse(s, i+1, j-1)

def reverse(s):
	return _reverse(s,0,len(s)-1)

if __name__ == '__main__':
	s = "Bangalore"

	print(f"String is : {s}")

	print(f"After reverse, the string is : {reverse(s)}")
