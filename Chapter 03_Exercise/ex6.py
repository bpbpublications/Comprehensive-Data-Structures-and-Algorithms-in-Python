# ex6.py : Write a program to swap adjacent elements of a single linked list
# (i) by exchanging info part (ii) by rearranging links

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

	def swap_adjacent_info(self):
		if self.start is None or self.start.link is None: # List empty or only one element in the list
			return

		p = self.start
		while p is not None and p.link is not None:
			q = p.link;
			temp = p.info;
			p.info = q.info;
			q.info = temp;
			p = q.link;

	def swap_adjacent(self):
		if self.start is None or self.start.link is None: # List empty or only one element in the list
			return

		r = p = self.start
		while p.link is not None:
			q = p.link
			p.link = q.link
			q.link = p

			if p is not self.start:
				r.link = q
			else:
				self.start = q
			r = p

			if p.link is not None:
				p = p.link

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

	list1.swap_adjacent_info()

	print("List1 items after swaping adjacent elements using info :")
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

	list2.swap_adjacent()

	print("List2 items after swaping adjacent elements using links :")
	list2.display()
