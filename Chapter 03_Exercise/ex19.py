# ex19.py : Write a method to remove duplicates from an unsorted single linked list.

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

	def remove_duplicates(self):
		p1 = self.start
	   
		while p1 is not None:
			p2 = p1
			while p2.link is not None:
				if p1.info == p2.link.info:
					p2.link = p2.link.link
				else:
					p2 = p2.link
			p1 = p1.link

if __name__ == '__main__':
	lst = SingleLinkedList()
	
	# Create the List
	lst.insert_at_beginning(45)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(35)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(10)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()

	lst.remove_duplicates()

	print("List items after removing duplicates :")
	lst.display()		
