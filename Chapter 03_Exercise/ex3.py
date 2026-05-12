# ex3.py : Write a method to check if two linked lists are identical. Two lists are identical if they have same number of elements 
# and the corresponding elements in both lists are same.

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

	def is_identical(self,list2):
		p1 = self.start
		p2 = list2.start

		while True:
			if p1 is None and p2 is None:
				return True
			if p1 is None or p2 is None:
				return False
			if p1.info is not p2.info:
				return False
			p1 = p1.link
			p2 = p2.link

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_beginning(50)
	list1.insert_at_beginning(40)
	list1.insert_at_beginning(30)
	list1.insert_at_beginning(20)
	list1.insert_at_beginning(10)

	# Create the List
	list2.insert_at_beginning(50)
	list2.insert_at_beginning(40)
	list2.insert_at_beginning(30)
	list2.insert_at_beginning(20)
	list2.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	print("List2 items :")
	list2.display()

	if list1.is_identical(list2):
		print("List1 and List2 are identical.")
	else:
		print("List1 and List2 are not identical.")	
