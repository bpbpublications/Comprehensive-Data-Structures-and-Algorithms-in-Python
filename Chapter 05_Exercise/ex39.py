# ex39.py : Write a recursive function to return the index of last occurrence of a character in a string.

def _find_char(s, ch, i):
	if i == 0:
		return -1

	if s[i-1] == ch:
		return i-1

	return _find_char(s,ch,i-1)

def find_char(s, ch):
	return _find_char(s,ch,len(s))

if __name__ == '__main__':
	s = "This is coding"
	ch = 'i'

	print(f"String is : {s}, character is : {ch}")

	print(f"Index is : {find_char(s,ch)}")
