# ex13.py : Copy a queue Q1 to another queue Q2.

class Node:
	def __init__(self,value):
		self.info = value 
		self.link = None

class QueueL:
	def __init__(self):
		self.front = None
		self.rear = None

	def is_empty(self):
		return self.front == None

	def enqueue(self, data):
		temp = Node(data)

		if self.is_empty(): #If queue is empty
			self.front = temp
		else:
			self.rear.link = temp

		self.rear = temp

	def dequeue(self):
		if self.is_empty():
			raise Exception("Queue is empty")
		else:
			ret_value = self.front.info
			self.front = self.front.link

		return ret_value

	def peek(self):
		if self.is_empty():
			raise Exception("Queue is empty")

		return self.front.info

	def display(self):
		if self.is_empty() is not True:
			p = self.front
			while p is not None:
				print(p.info)
				p = p.link
		else:
			print("Queue is empty")

	def size(self):
		count = 0

		p = self.front
		while p is not None:
			count += 1
			p = p.link

		return count

if __name__ == '__main__':
	qu1 = QueueL()
	qu2 = QueueL()

	try:
		qu1.enqueue(1)
		qu1.enqueue(2)
		qu1.enqueue(3)
		qu1.enqueue(4)
		qu1.enqueue(5)

		print("Queue1 Items :")
		qu1.display()

		for i in range(qu1.size()):
			qu1.enqueue(qu1.peek())
			qu2.enqueue(qu1.peek())
			qu1.dequeue()

		print("After copy queue1 items :")
		qu1.display()

		print("After copy queue2 items :")
		qu2.display()
	except Exception as e:
		print(e)
