# ex30.py : Write a method to combine the alternate nodes of two None terminated single linked lists.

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

	def combine_alternate_nodes(self, list):
		p1 = self.start
		p2 = list.start

		if p1 is None: # If first list is empty
			self.start = list.start
			list.start = None
			return

		if p2 is None: # If second list is empty
			return

		while p1.link is not None and p2 is not None:
			pnext = p1.link
			p1.link = p2
			p1 = pnext
			pnext = p2.link
			p2.link = p1
			p2=pnext

		if p1.link is None:
			p1.link = p2

		list.start = None

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	
	# Create the List1
	list1.insert_at_beginning(50)
	list1.insert_at_beginning(40)
	list1.insert_at_beginning(30)
	list1.insert_at_beginning(20)
	list1.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	# Create the List2
	list2.insert_at_beginning(35)
	list2.insert_at_beginning(25)
	list2.insert_at_beginning(15)

	print("List2 items :")
	list2.display()

	list1.combine_alternate_nodes(list2)

	print("After combining alternate nodes, list1 items :")
	list1.display()

	print("List2 items :")
	list2.display()		
