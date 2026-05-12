# ex8.py : Write a program to swap the first and last elements of a single linked list
# (i) by exchanging info part (ii) by rearranging links.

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

	def swap_first_last_info(self):
		p = self.start

		if p is None or p.link is None: # List empty or ony one element in the list
			return

		while p.link is not None:
			p = p.link

		# Now p refers to last node
		self.start.info, p.info = p.info, self.start.info

	def swap_first_last(self):
		p = self.start
		if p is None or p.link is None: # List empty or only one element in the list
			return

		if p.link.link is None: # only two elements
			p.link.link = self.start
			self.start = p.link
			p.link = None
			return
		
		while p.link.link is not None:
			p = p.link
		
		# Now p points to second last node
		p.link.link = self.start.link
		psave = p.link
		p.link = self.start
		p.link.link = None
		self.start = psave

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_beginning(8)
	list1.insert_at_beginning(7)
	list1.insert_at_beginning(6)
	list1.insert_at_beginning(5)
	list1.insert_at_beginning(4)
	list1.insert_at_beginning(3)
	list1.insert_at_beginning(2)
	list1.insert_at_beginning(1)

	print("List1 items :")
	list1.display()

	list1.swap_first_last_info()

	print("List1 items after swaping first and last elements using info :")
	list1.display()

	# Create the List
	list2.insert_at_beginning(8)
	list2.insert_at_beginning(7)
	list2.insert_at_beginning(6)
	list2.insert_at_beginning(5)
	list2.insert_at_beginning(4)
	list2.insert_at_beginning(3)
	list2.insert_at_beginning(2)
	list2.insert_at_beginning(1)

	print("List2 items :")
	list2.display()

	list2.swap_first_last()

	print("List2 items after swaping first and last elements using links :")
	list2.display()		
