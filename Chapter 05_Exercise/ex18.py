# ex18.py : Write a recursive function to display a line of text in reverse order.

def reverse_line(line, i):
	if i == 1:
		print(line[0],end='')
		return
	else:
		print(line[i-1],end='')
		reverse_line(line, i-1)

if __name__ == '__main__':
	line = "There is a man in a hut";

	print("Line is : " + line);

	print("Reversed line is : ")
	reverse_line(line,len(line))
