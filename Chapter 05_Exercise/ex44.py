# ex44.py : Write a function to print all possible permutations of a string.

def swap(s, p, current_p):
	temp = s[p]
	s = s[:p] + s[current_p] + s[p+1:]
	s = s[:current_p] + temp + s[current_p+1:]

	return s

def permutation1(s, current_p):
	if len(s) == current_p+1:
		print(s + "\t",end='')
	else:
		p = current_p
		while len(s) != p:
			s = swap(s,p,current_p)
			permutation1(s, current_p+1)
			s = swap(s,p,current_p);
			p += 1

def permutation2(s, start_index, last_index):
	if start_index == last_index:
		for i in range(last_index+1):
			print(s[i],end='')
		print("\t",end='')
	else:
		for i in range(start_index,last_index+1):
			s = swap(s,start_index,i)
			permutation2(s,start_index+1,last_index)
			s = swap(s,start_index,i)

if __name__ == '__main__':
	s = "abc"

	permutation1(s,0);
	print()
	
	permutation2(s,0,len(s)-1)
	print()
