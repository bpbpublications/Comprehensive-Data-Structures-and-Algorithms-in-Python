# ex7.py : Write a program to swap adjacent elements of a double linked list by rearranging links.

class Node:
	def __init__(self,value):
		self.info = value 
		self.prev = None
		self.next = None

class DoublyLinkedList:
	def __init__(self):
		self.start = None

	def is_empty(self):
		return self.start == None
	
	def insert_at_beginning(self, data):
		temp = Node(data)
		if not self.is_empty():
			temp.next = self.start
			self.start.prev = temp

		self.start = temp
	
	def display(self):
		if not self.is_empty():
			p = self.start
			while p is not None:
				print(f"{p.info} ",end='')
				p = p.next
			print()
		else:
			print("List is empty")

	def swap_adjacent(self):
		if self.start is None or self.start.next is None: # List empty or only one element in the list
			return
		
		p = self.start
		while p.next is not None:
			q = p.next
			p.next = q.next
			q.prev = p.prev
			if q.next is not None:
				q.next.prev = p
			q.next=p
			if p is not self.start:
				p.prev.next = q
			else:
				self.start = q
			p.prev = q
			if p.next is not None:
				 p = p.next

if __name__ == '__main__':
	lst = DoublyLinkedList()
	
	# Create the List
	lst.insert_at_beginning(8)
	lst.insert_at_beginning(7)
	lst.insert_at_beginning(6)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(4)
	lst.insert_at_beginning(3)
	lst.insert_at_beginning(2)
	lst.insert_at_beginning(1)

	print("List items :")
	lst.display()

	lst.swap_adjacent()

	print("List items after swaping adjacent elements using links :")
	lst.display()
