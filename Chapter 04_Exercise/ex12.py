# ex12.py : Copy the contents of a stack S1 to another stack S2 using one temporary stack.

class Stack:
	def __init__(self, size=5):
		self.MAX_SIZE = size
		self.list_items = [None] * self.MAX_SIZE
		self.top = -1
	
	def is_empty(self):
		return self.top == -1
	
	def is_full(self):
		return self.top == self.MAX_SIZE-1
	
	def push(self, data):
		if self.is_full():
			print("Stack Overflow")
		else:
			self.top += 1
			self.list_items[self.top] = data
	
	def pop(self):
		if self.is_empty():
			raise Exception("Stack is empty")

		ret_value = self.list_items[self.top]
		self.top -= 1

		return ret_value
	
	def peek(self):
		if self.is_empty():
			raise Exception("Stack is empty")

		return self.list_items[self.top]

	def size(self):
		return self.top+1

	def display(self):
		if self.is_empty():
			print("Stack is empty")
		else:
			i = self.top
			while i >= 0:
				print(self.list_items[i])
				i -= 1

if __name__ == '__main__':
	st1 = Stack()
	st2 = Stack()
	temp = Stack()

	try:
		st1.push(10)
		st1.push(20)
		st1.push(30)
		st1.push(40)
		st1.push(50)

		print("Stack1 Items :")
		st1.display()

		while not st1.is_empty():
			temp.push(st1.pop())

		print("Temporary stack items :")
		temp.display()

		while not temp.is_empty():
			st1.push(temp.peek())
			st2.push(temp.peek())
			temp.pop()

		print("Stack1 Items :")
		st1.display()

		print("Stack2 Items :")
		st2.display()
	except Exception as e:
		print(e)
