# ex20.py : Write a method to create a linked list that is intersection of two single linked lists, i.e. it contains only the 
# elements which are common to both the lists.

class Node:
	def __init__(self,value):
		self.info = value 
		self.link = None

class SingleLinkedList:
	def __init__(self):
		self.start = None	

	def is_empty(self):
		return (self.start == None)
	
	def insert_at_end(self, data):
		temp = Node(data)

		if self.is_empty():
			self.start = temp
		else:
			p = self.start
			while p.link is not None:
				p = p.link

			p.link = temp
	
	def display(self):
		if not self.is_empty():
			p = self.start 
			while p is not None:
				print(f"{p.info} ",end='')
				p = p.link
			print()
		else:			
			print("List is empty")

	def _is_present(self, data):
		p = self.start

		while p is not None:
			if p.info == data:
				return True
			p = p.link

		return False

	def intersection_lists(self, list2, list3):
		p = self.start

		while p is not None:
			if list2._is_present(p.info):
				list3.insert_at_end(p.info)
			p=p.link

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	list3 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_end(10)
	list1.insert_at_end(20)
	list1.insert_at_end(30)
	list1.insert_at_end(40)
	list1.insert_at_end(50)
	list1.insert_at_end(60)

	print("List1 items :")
	list1.display()

	# Create the List
	list2.insert_at_end(10)
	list2.insert_at_end(15)
	list2.insert_at_end(30)
	list2.insert_at_end(35)
	list2.insert_at_end(40)
	list2.insert_at_end(60)

	print("List2 items :")
	list2.display()

	list1.intersection_lists(list2,list3)
	print("Intersection of List1 and List2 :")
	list3.display()		
