# ex9.py : Write a method to move the largest element to the end of a single linked list.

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

	def move_largest_to_end(self):
		if self.start is None:
			return
		
		p = self.start
		while p.link is not None:
			if p.info > p.link.info:
				p.info, p.link.info = p.link.info, p.info
			p = p.link;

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

	lst.move_largest_to_end()

	print("List items after moving largest to end :")
	lst.display()		
