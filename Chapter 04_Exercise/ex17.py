# ex17.py : Write a program for converting an infix expression to prefix and evaluating that prefix expression.
# It will evaluate only single digit numbers.

def power(b, a):
	result = 1

	i = 1
	while i <= a:
		result *= b
		i += 1

	return result

def evaluate_prefix(prefix):
	temp = 0
	st = []	# list as stack
	
	prefix = prefix[::-1]
	for symbol in prefix:
		if ord(symbol)-ord('0') >= 0 and ord(symbol)-ord('0') <= 9:
			st.append(ord(symbol)-ord('0'))
		else:
			b = st.pop()
			a = st.pop()

			if symbol == '+':
				temp = b+a
			elif symbol == '-':
				temp = b-a
			elif symbol == '*':
				temp = b*a
			elif symbol == '/':
				temp = b//a
			elif symbol == '%':
				temp = b%a
			elif symbol == '^':
				temp = power(b, a)

			st.append(temp);

	return st.pop()

# This method returns the precedence of the operator
def precedence(symbol):
	if symbol == ')':
		return 0
	elif symbol in '+-':
		return 1
	elif symbol in '*/%':
		return 2
	elif symbol == '^':
		return 3
	else:
		return 0

def infix_to_prefix(infix):
	prefix = ""
	st = [] # list as stack

	infix = infix[::-1]
	
	for symbol in infix:

		if symbol == ')':
			st.append(symbol)
		elif symbol == '(':
			while st[len(st)-1] != ')':
				prefix += st.pop()
			st.pop();		
		elif symbol in '+-*/%^':
			while len(st) != 0 and ( precedence(st[len(st)-1]) > precedence(symbol) ):
				prefix += st.pop()
			st.append(symbol)
		else: #if an operand comes
				prefix += symbol;

	while len(st) != 0:
		prefix += st.pop()

	prefix = prefix[::-1]
	
	return prefix
	
if __name__ == '__main__':
	infix = "7+5*3^2/(9-2^2)+6*4";

	print(f"Infix expression is : {infix}")

	prefix = infix_to_prefix(infix)

	print("Prefix expression is :")
	print(prefix)

	print("Value of expression is :")
	print(evaluate_prefix(prefix))
