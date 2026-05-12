# ex43.py : Write a function to convert a string of number to an integer.

def _string_to_number(s, num, i):
	if len(s) == i:
		return num
	
	num = num*10 + ord(s[i])-ord('0')
	
	return _string_to_number(s,num,i+1)

def string_to_number(s):
	return _string_to_number(s,0,0)

if __name__ == '__main__':
	s = "12340"
	print(f"String {s} in number : {string_to_number(s)}")
