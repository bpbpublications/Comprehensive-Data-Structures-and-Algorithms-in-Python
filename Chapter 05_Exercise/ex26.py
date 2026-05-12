# ex26.py : Write a recursive function that displays a positive integer in words.

def integer_to_words(n):
	if n==0:
		return

	integer_to_words(n//10)

	x = n%10
	
	if x == 0:
		print("zero ",end='')
	elif x == 1:
		print("one ",end='')
	elif x == 2:
		print("two ",end='')
	elif x == 3:
		print("three ",end='')
	elif x == 4: 
		print("four ",end='')
	elif x == 5:
		print("five ",end='')
	elif x == 6:
		print("six ",end='')
	elif x == 7:
		print("seven ",end='')
	elif x == 8:
		print("eight ",end='')
	elif x == 9:
		print("nine ",end='')

if __name__ == '__main__':
	num = 12340
	print(f"{num} in words :")
	integer_to_words(num)
	print()
