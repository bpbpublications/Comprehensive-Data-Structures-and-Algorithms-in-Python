# ex8.java : Implement a stack with one queue.

from collections import deque

class Stack:
	def __init__(self):
		self.qu = deque()

	def is_empty(self):
		return len(self.qu) == 0
	
	def push(self, data):
		self.qu.append(data)

		for i in range(len(self.qu)-1):
			self.qu.append(self.qu.popleft())

	def pop(self):
		if len(self.qu) == 0:
			raise Exception("Stack is empty")

		ret_value = self.qu.popleft()

		return ret_value
	
	def peek(self):
		if len(self.qu) == 0:
			raise Exception("Stack is empty")

		ret_value = self.qu.popleft()
		self.qu.append(ret_value)

		for i in range(len(self.qu)-1):
			self.qu.append(self.qu.popleft())
			
		return ret_value

	def size(self):
		return len(self.qu)

	def display(self):
		if len(self.qu) == 0:
			print("Stack is empty")
		else:
			for i in range(len(self.qu)):
				item = self.qu.popleft()
				print(item)
				self.qu.append(item)

if __name__ == '__main__':
	st = Stack()

	try:
		print(f"Is stack empty : {st.is_empty()}")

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
