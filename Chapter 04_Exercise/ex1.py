# ex1.py : Implement a stack in a list A, using A[0] as the top.

class Stack:
	def __init__(self, size=5):
		self.MAX_SIZE = size
		self.list_items = [None] * self.MAX_SIZE
		self.top = 0
		
	def is_empty(self):
		return self.top == 0
	
	def is_full(self):
		return self.top == self.MAX_SIZE

	def push(self, data):
		if self.is_full():
			print("Stack Overflow")
		else:
			self.list_items[self.top] = data
			self.top += 1
	
	def pop(self):
		if self.is_empty():
			raise Exception("Stack is empty")

		self.top -= 1
		ret_value = self.list_items[self.top]

		return ret_value
	
	def peek(self):
		if self.is_empty():
			raise Exception("Stack is empty")

		return self.list_items[self.top-1]
	
	def size(self):
		return self.top

	def display(self):
		if self.is_empty():
			print("Stack is empty")
		else:
			i = self.top-1
			while i >= 0:
				print(self.list_items[i])
				i -= 1

if __name__ == '__main__':
	st = Stack()

	try:
		st.push(1)
		st.push(2)
		st.push(3)
		st.push(4)

		print("Stack Items :")
		st.display()
		print(f"Top Item : {st.peek()}")
		print(f"Total items : {st.size()}")

		print(f"Popped Item : {st.pop()}")
		print("Stack Items :")
		st.display()

		st.push(4)
		st.push(5)

		print("Stack Items :")
		st.display()

		print(f"Popped Item : {st.pop()}")
		print(f"Popped Item : {st.pop()}")
		print(f"Popped Item : {st.pop()}")
		print(f"Popped Item : {st.pop()}")
		print(f"Popped Item : {st.pop()}")

		print("Stack Items :")
		st.display()			
	except Exception as e:
		print(e)
