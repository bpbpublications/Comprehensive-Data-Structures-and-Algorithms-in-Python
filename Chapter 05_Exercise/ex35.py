# ex35.py : Write a recursive function to count the number of vowels in a string.

def _count_vowels(s, i):
	if len(s) == i:
		return 0

	if s[i] in 'aeiouAEIOU':
		return 1 + _count_vowels(s,i+1)
	else:
		return _count_vowels(s,i+1)

def count_vowels(s):
	return _count_vowels(s,0)

if __name__ == '__main__':
	s = "This is recursion"

	print(f"String is : {s}")
	print(f"Number of vowels : {count_vowels(s)}")
