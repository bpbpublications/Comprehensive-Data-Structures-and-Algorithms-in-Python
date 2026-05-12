# ex7.py : Implement a stack using 2 queues.

from collections import deque

class Stack:
	def __init__(self):
		self.qu1 = deque()
		self.qu2 = deque()

	def is_empty(self):
		return len(self.qu1) == 0
		
	def push(self, data):
		while len(self.qu1) != 0:
			self.qu2.append(self.qu1.popleft())

		self.qu1.append(data)
		while len(self.qu2) != 0:
			self.qu1.append(self.qu2.popleft())

	def pop(self):
		if len(self.qu1) == 0:
			raise Exception("Stack is empty")

		ret_value = self.qu1.popleft()

		return ret_value
	
	def peek(self):
		if len(self.qu1) == 0:
			raise Exception("Stack is empty")

		ret_value = self.qu1.popleft()
		
		while len(self.qu1) != 0:
			self.qu2.append(self.qu1.popleft())

		self.qu1.append(ret_value)
		while len(self.qu2) != 0:
			self.qu1.append(self.qu2.popleft())		
		
		return ret_value

	def size(self):
		return len(self.qu1)

	def display(self):
		if len(self.qu1) == 0:
			print("Stack is empty")
		else:
			while len(self.qu1) != 0:
				item = self.qu1.popleft()
				self.qu2.append(item)
				print(item)

			while len(self.qu2) != 0:
				self.qu1.append(self.qu2.popleft())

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
