# ex49.py : Write a recursive function to print alternate nodes of a single linked list.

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

	def _display_alternate_nodes(self, p):
		if p==None:
			return

		print(f"{p.info} ",end='')
		
		if p.link!=None:
			self._display_alternate_nodes(p.link.link)

	def display_alternate_nodes(self):
		if not self.is_empty():
			self._display_alternate_nodes(self.start)
			print()
		else:
			print("List is empty")

if __name__ == '__main__':
	lst = SingleLinkedList()

	# Create the List
	lst.insert_at_beginning(50)
	lst.insert_at_beginning(40)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()		

	print("List alternate items :")
	lst.display_alternate_nodes()
