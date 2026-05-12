# ex5.py : Write a program to implement 2 queues in a list.

class Queue:
	def __init__(self, size=6):
		self.MAX_SIZE = size
		self.queue_list = [None] * self.MAX_SIZE
		self.front_A = -1
		self.rear_A = -1
		self.front_B = self.MAX_SIZE
		self.rear_B = self.MAX_SIZE

	def is_empty_A(self):
		return self.front_A==-1
	
	def is_empty_B(self):
		return self.front_B == self.MAX_SIZE
	
	def is_full(self):
		return self.rear_A == self.rear_B-1
	
	def enqueue_A(self, data):
		if self.is_full():
			print("Queue Overflow")
		else:
			if self.front_A == -1:
				self.front_A = 0

			self.rear_A = self.rear_A+1
			self.queue_list[self.rear_A] = data
	
	def enqueue_B(self, data):
		if self.is_full():
			print("Queue Overflow")
		else:
			if self.front_B == self.MAX_SIZE:
				self.front_B = self.MAX_SIZE-1

			self.rear_B = self.rear_B-1
			self.queue_list[self.rear_B] = data
	
	def dequeue_A(self):
		if self.is_empty_A():
			raise Exception("Queue is empty")

		ret_value = self.queue_list[self.front_A]
		self.front_A += 1

		if self.front_A==self.rear_A+1:
			self.front_A = -1
			self.rear_A = -1

		return ret_value
	
	def dequeue_B(self):
		if self.is_empty_B():
			raise Exception("Queue is empty")

		ret_value = self.queue_list[self.front_B]
		self.front_B -= 1

		if self.front_B==self.rear_B-1:
			self.front_B = self.MAX_SIZE
			self.rear_B = self.MAX_SIZE

		return ret_value
	
	def display_A(self):
		print(f"front_A = {self.front_A} rear_A = {self.rear_A}")

		if self.is_empty_A():
			print("Queue is empty")
		else:
			for i in range(self.front_A,self.rear_A+1):
				print(self.queue_list[i])

	def display_B(self):
		print(f"front_B = {self.front_B} rear_B = {self.rear_B}")

		if self.is_empty_B():
			print("Queue is empty")
		else:
			for i in range(self.front_B,self.rear_B-1,-1):
				print(self.queue_list[i])

if __name__ == '__main__':
	qu = Queue()

	try:
		# For Queue A
		qu.enqueue_A(1)
		qu.enqueue_A(2)
		qu.enqueue_A(3)

		print("Queue A Items :")
		qu.display_A()

		print(f"Queue A deleted Item : {qu.dequeue_A()}")
		print("Queue A Items :")
		qu.display_A()

		print(f"Queue A deleted Item : {qu.dequeue_A()}")
		print("Queue A Items :")
		qu.display_A()

		print(f"Queue A deleted Item : {qu.dequeue_A()}")
		print("Queue A Items :")
		qu.display_A()

		qu.enqueue_A(4)
		qu.enqueue_A(5)
		qu.enqueue_A(6)
		print("Queue A Items :")
		qu.display_A()

		# For Queue B
		qu.enqueue_B(7)
		qu.enqueue_B(8)
		qu.enqueue_B(9)

		print("Queue B Items :")
		qu.display_B()

		print(f"Queue B deleted Item : {qu.dequeue_B()}")
		print("Queue B Items :")
		qu.display_B()

		print(f"QueueB deleted Item : {qu.dequeue_B()}")
		print("QueueB Items :")
		qu.display_B()

		print(f"Queue B deleted Item : {qu.dequeue_B()}")
		print("Queue B Items :")
		qu.display_B()

		qu.enqueue_B(10)
		qu.enqueue_B(11)
		qu.enqueue_B(12)

		print("Queue B Items :")
		qu.display_B()

		# Now queue is full
		qu.enqueue_B(14)
	except Exception as e:
		print(e)
