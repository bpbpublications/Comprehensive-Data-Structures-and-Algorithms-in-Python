# ex4.py : Write a method to create a copy of a single linked list.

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

	def copy_list(self,list):
		if self.start is None:
			return
	   	
		p1 = self.start
		temp = Node(p1.info)
		p2 = list.start = temp
		p1 = p1.link

		while p1 is not None:
			temp = Node(p1.info)
			p2.link = temp
			p2 = temp
			p1 = p1.link

		p2.link = None

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_beginning(50)
	list1.insert_at_beginning(40)
	list1.insert_at_beginning(30)
	list1.insert_at_beginning(20)
	list1.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	# Copy list1 items to list2
	list1.copy_list(list2)

	print("List2 items :")
	list2.display()
