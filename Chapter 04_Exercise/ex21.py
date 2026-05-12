# ex21.py : Write a program to convert prefix expression to postfix.

def prefix_to_postfix(prefix):
	st = []
	prefix = prefix[::-1]

	for symbol in prefix:
		if symbol in '+-*/%^':
			operand1 = st.pop()
			operand2 = st.pop()
			strin = operand1
			strin += operand2
			strin += symbol;
			st.append(strin)
		else: # if an operand comes
				st.append(symbol)

	return st.pop()

if __name__ == '__main__':	
	prefix = "+-+A/BC*DEF"

	print(f"Prefix expression is : {prefix}")

	print("Postfix expression is :")
	print(prefix_to_postfix(prefix))
