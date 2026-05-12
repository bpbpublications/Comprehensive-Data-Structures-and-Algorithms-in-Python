# ex51.py : Write a recursive method to insert a node in a sorted single linked list.

class Node:
	def __init__(self,value):
		self.info = value 
		self.link = None

class SortedLinkedList:
	def __init__(self):
		self.start = None
		
	def is_empty(self):
		return (self.start == None)

	def display(self):
		if not self.is_empty():
			p = self.start 
			while p is not None:
				print(f"{p.info} ",end='')
				p = p.link
			print()
		else:			
			print("List is empty")

	def _insert(self, p, data):
		if p == None or data < p.info:
			temp = Node(data)
			temp.link = p
			return temp

		p.link = insert(p.link, data)

		return p

	def insert(self, data):
		self.start = self._insert(self.start, data)

if __name__ == '__main__':
	lst = SortedLinkedList()

	# Create the List
	lst.insert(50)
	lst.insert(40)
	lst.insert(30)
	lst.insert(20)
	lst.insert(10)

	print("List items :")
	lst.display()
