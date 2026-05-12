# ex14.py : Implement a data structure that supports stack push and pop operations and returns the minimum element.

class Node:
	def __init__(self,value,minimum):
		self.info = value
		self.min = minimum
		self.link = None

class StackL:
	def __init__(self):
		self.top = None
    
	def is_empty(self):
		return self.top == None
   
	def push(self, data):
		if self.top is None or self.top.min>data:
			min = data
		else:
    			min = self.top.min

		temp = Node(data, min)
		if not self.is_empty():
			temp.link = self.top

		self.top = temp
    
	def pop(self):
		if self.is_empty():
			raise Exception("Stack is empty")
		else:
			ret_value = self.top.info
			self.top = self.top.link

		return ret_value
    
	def peek(self):
		if self.is_empty():
			raise Exception("Stack is empty")

		return self.top.info

	def display(self):
		if self.is_empty() is not True:
			p = self.top
			while p is not None:
				print(p.info)
				p = p.link
		else:
			print("Stack is empty")    
    
	def size(self):
		count = 0

		p = self.top
		while p is not None:
			count += 1
			p = p.link

		return count

	def min(self):
		if self.is_empty():
			raise Exception("Stack is empty")

		return self.top.min

if __name__ == '__main__':
	st = StackL()

	try:
		st.push(20)
		st.push(10)
		st.push(8)
		st.push(30)
		st.push(40)

		print("Stack Items :")
		st.display()

		print(f"Minimum item in stack : {st.min()}")

	except Exception as e:
		print(e)
