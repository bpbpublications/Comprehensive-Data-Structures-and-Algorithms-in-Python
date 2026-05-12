# ex4.py : Write a program to implement 2 stacks in a list of size N.

class Stack:
	def __init__(self, size=10):
		self.MAX_SIZE = size
		self.list_items = [None] * self.MAX_SIZE
		self.top_A = -1
		self.top_B = self.MAX_SIZE
	
	def is_full(self):
		return self.top_A == self.top_B-1
	
	def push_A(self, data):
		if self.is_full():
			print("Stack Overflow")
		else:
			self.top_A += 1
			self.list_items[self.top_A] = data
	
	def push_B(self, data):
		if self.is_full():
			print("Stack Overflow")
		else:
			self.top_B -= 1
			self.list_items[self.top_B] = data
	
	def pop_A(self):
		if self.top_A==-1:
			raise Exception("Stack is empty")

		ret_value = self.list_items[self.top_A]
		self.top_A -= 1

		return ret_value
	
	def pop_B(self):
		if self.top_B==self.MAX_SIZE:
			raise Exception("Stack is empty")

		ret_value = self.list_items[self.top_B]
		self.top_B += 1

		return ret_value
	
	def display_A(self):
		if self.top_A==-1:
			print("Stack A is empty")
		else:
			i = self.top_A
			while i>=0:
				print(self.list_items[i])
				i -= 1

	def display_B(self):
		if self.top_B==self.MAX_SIZE:
			print("Stack B is empty")
		else:
			for i in range(self.top_B,self.MAX_SIZE):
				print(self.list_items[i])

if __name__ == '__main__':
	st = Stack()

	try:
		st.push_A(1)
		st.push_A(2)
		st.push_A(3)
		st.push_A(4)

		print("Stack A Items :")
		st.display_A()

		print(f"Stack A Popped Item : {st.pop_A()}")
		print("Stack A Items :")
		st.display_A()

		st.push_A(4)
		st.push_A(5)

		print("Stack A Items :")
		st.display_A()

		st.push_B(6)
		st.push_B(7)
		st.push_B(8)
		st.push_B(9)

		print("Stack B Items :")
		st.display_B()

		print(f"Stack B Popped Item : {st.pop_B()}")
		print("Stack B Items :")
		st.display_B()

		st.push_B(9)
		st.push_B(10)

		print("StackB Items :")
		st.display_B()

		st.push_A(11)
		st.push_B(12)

		print(f"Stack A Popped Item : {st.pop_A()}")
		print(f"Stack A Popped Item : {st.pop_A()}")
		print(f"Stack A Popped Item : {st.pop_A()}")
		print(f"Stack A Popped Item : {st.pop_A()}")
		print(f"Stack A Popped Item : {st.pop_A()}")

		print("Stack A Items :")
		st.display_A()

		print(f"Stack B Popped Item : {st.pop_B()}")
		print(f"Stack B Popped Item : {st.pop_B()}")
		print(f"Stack B Popped Item : {st.pop_B()}")
		print(f"Stack B Popped Item : {st.pop_B()}")
		print(f"Stack B Popped Item : {st.pop_B()}")

		print("Stack B Items :")
		st.display_B()
	except Exception as e:
		print(e)