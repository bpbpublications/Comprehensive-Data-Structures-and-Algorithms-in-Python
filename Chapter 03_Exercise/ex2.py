# ex2.py : Write a method to find the smallest and largest element of a single linked list.

class Node:
	def __init__(self,value):
		self.info = value 
		self.link = None

class SingleLinkedList:
	def __init__(self):
		self.start = None	

	def is_empty(self):
		return (self.start == None)

	def insert_at_beginning(self, data):
		temp = Node(data)
		if not self.is_empty():
			temp.link = self.start
			
		self.start = temp

	def display(self):
		if not self.is_empty():
			p = self.start 
			while p is not None:
				print(f"{p.info} ",end='')
				p = p.link
			print()
		else:			
			print("List is empty")

	def smallest(self):
		small = self.start.info;

		p = self.start;
		while p is not None:
			if p.info < small:
				small = p.info
			p = p.link

		return small

	def largest(self):
		large = self.start.info

		p = self.start
		while p is not None:
			if p.info > large:
				large = p.info
			p = p.link

		return large

if __name__ == '__main__':
	lst = SingleLinkedList()

	# Create the List
	lst.insert_at_beginning(7)
	lst.insert_at_beginning(3)
	lst.insert_at_beginning(6)
	lst.insert_at_beginning(11)
	lst.insert_at_beginning(9)
	lst.insert_at_beginning(8)
	lst.insert_at_beginning(1)
	lst.insert_at_beginning(4)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(2)

	print("List items :")
	lst.display()

	print(f"Smallest element : {lst.smallest()}")
	print(f"Largest element : {lst.largest()}")
