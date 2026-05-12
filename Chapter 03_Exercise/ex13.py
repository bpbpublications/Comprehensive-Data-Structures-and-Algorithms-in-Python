# ex13.py : Write a program to remove first node of the list and insert it at the end, without changing info part of any node.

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

	def remove_first_insert_at_end(self):
		p = self.start

		if self.start is None or self.start.link is None: # list empty or only one element in the list
			return

		while p.link is not None:
			p = p.link

		# Now p refers to last node
		p.link = self.start
		self.start = self.start.link
		p.link.link = None

if __name__ == '__main__':
	lst = SingleLinkedList()
	
	# Create the List
	lst.insert_at_beginning(80)
	lst.insert_at_beginning(70)
	lst.insert_at_beginning(60)
	lst.insert_at_beginning(50)
	lst.insert_at_beginning(40)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()

	lst.remove_first_insert_at_end()

	print("List items after removing first and inserting at end :")
	lst.display()		
