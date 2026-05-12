# ex20.py : Write a program to convert postfix expression to prefix.

def postfix_to_prefix(postfix):
	st = [] # list as stack

	for symbol in postfix:
		if symbol in '+-*/%^':
			operand1 = st.pop()
			operand2 = st.pop()

			strin = symbol
			strin += operand2
			strin += operand1
			st.append(strin)
		else: # if an operand comes
				st.append(symbol)

	return st.pop()

if __name__ == '__main__':	
	postfix = "ABC*-DE-F*G/H/+";

	print(f"Postfix expression is : {postfix}")

	print("Prefix expression is :")
	print(postfix_to_prefix(postfix))
