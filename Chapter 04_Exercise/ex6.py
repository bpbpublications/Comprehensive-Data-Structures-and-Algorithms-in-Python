# ex6.py : Implement a queue using 2 stacks.

class Queue:
	def __init__(self, size=5):
		self.instack = []
		self.outstack = []

	def is_empty(self):
		return len(self.instack)==0 and len(self.outstack)==0

	def enqueue(self,data):
		self.instack.append(data)

	def dequeue(self):
		if self.is_empty():
			raise Exception("Queue is empty")

		if len(self.outstack)==0:
			while len(self.instack) != 0:
				self.outstack.append(self.instack.pop())

		ret_value = self.outstack.pop()

		return ret_value
	
	def peek(self):
		if self.is_empty():
			raise Exception("Queue is empty")

		if len(self.outstack) == 0:
			while len(self.instack) != 1:
				self.outstack.append(self.instack.pop())

		ret_value = self.instack.pop()
		self.outstack.append(ret_value)

		return ret_value
	
	def display(self):
		if self.is_empty():
			print("Queue is empty");
		else:
			instack_size = len(self.instack)
			while len(self.outstack) != 0:
				item = self.outstack.pop()
				print(item)
				self.instack.append(item)

			while len(self.instack) != 0:
				self.outstack.append(self.instack.pop())

			for i in range(instack_size):
				item = self.outstack.pop()
				print(item)
				self.instack.append(item)
	
	def size(self):
		ret_value = 0

		if not self.is_empty():
			ret_value = len(self.instack) + len(self.outstack)

		return ret_value

if __name__ == '__main__':
	qu = Queue()

	try:
		print(f"Is queue empty : {qu.is_empty()}")

		qu.enqueue(1)
		qu.enqueue(2)
		qu.enqueue(3)
		qu.enqueue(4)

		print("Queue Items :")
		qu.display()
		print(f"Front Item : {qu.peek()}")
		print(f"Total items : {qu.size()}")

		print(f"Deleted Item : {qu.dequeue()}")
		print("Queue Items :")
		qu.display()

		qu.enqueue(5)

		print("Queue Items :")
		qu.display()

		print(f"Deleted Item : {qu.dequeue()}")
		print(f"Deleted Item : {qu.dequeue()}")
		print(f"Deleted Item : {qu.dequeue()}")
		print(f"Deleted Item : {qu.dequeue()}")

		print("Queue Items :")
		qu.display()
	except Exception as e:
		print(e)
