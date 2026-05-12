# ex11.py : Write a method to sort a linked list using insertion sort.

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
	
	def insertion_sort(self):
		if self.start is None:
			return

		# last refers to last node of sorted part
		last = self.start # Initially only first node is in the sorted part
		while last.link is not None:
			q = last.link # q refers to the node that is to be inserted
			if q.info < self.start.info: # If item to be inserted is less than first element of list then insert it at the beginning and change start
				last.link = q.link
				q.link = self.start
				self.start = q
			else: # start searching from the beginning of the list
				p1 = self.start
				p2 = self.start.link
				while q.info > p2.info:
					p1 = p2
					p2 = p2.link

				if q == p2: # If item to be inserted is at its proper place, then make last refer to it
					last = q
				else: # insert the node at proper place
					last.link = q.link
					q.link = p2
					p1.link = q

if __name__ == '__main__':
	lst = SingleLinkedList()

	# Create the List
	lst.insert_at_beginning(40)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(50)
	lst.insert_at_beginning(10)
	lst.insert_at_beginning(20)

	print("Unsorted list is :")
	lst.display()

	lst.insertion_sort()
	print("Sorted list is :")
	lst.display()
