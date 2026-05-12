# ex14.py : Write a program to remove the last node of the list and insert it in the beginning, without changing info part of any node.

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

	def remove_last_insert_at_beginning(self):
		p = self.start

		if self.start is None or self.start.link is None: # list empty or only one element in the list
			return

		# p has to refer to second last node
		while p.link.link is not None:
			p = p.link

		p.link.link = self.start
		self.start = p.link
		p.link = None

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

	lst.remove_last_insert_at_beginning()

	print("List items after removing last and inserting at beginning :")
	lst.display()	
