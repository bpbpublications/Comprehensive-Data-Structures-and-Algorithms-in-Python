# ex29.py : Write a method to split a single linked list into two lists such that the alternate nodes (even numbered nodes) go 
# to a new list.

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

	def alternate_split(self, list):
		if self.start is None:
			return
		
		list.start = self.start.link
		
		prev = self.start
		p = self.start.link
		
		while p is not None:
			prev.link = p.link
			prev = prev.link

			if prev is None:
				p.link = None
			else:
				p.link = prev.link
			p = p.link

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_beginning(80)
	list1.insert_at_beginning(70)
	list1.insert_at_beginning(60)
	list1.insert_at_beginning(50)
	list1.insert_at_beginning(40)
	list1.insert_at_beginning(30)
	list1.insert_at_beginning(20)
	list1.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	list1.alternate_split(list2)

	print("After alternate splitting list1 items :")
	list1.display()

	print("List2 items :")
	list2.display()
