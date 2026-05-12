# ex13.py

def func(s, i, ch):
	if i == len(s):
		return 0;

	if s[i] == ch:
		return 1 + func(s, i+1, ch); 
	return func(s, i+1, ch); 

if __name__ == '__main__':
	s = "data structures and algorithms"
	ch = 't'

	print(func(s, 0, ch))
