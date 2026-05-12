# ex5.py : Given a linked list L, write a method to create a single linked list that is reverse of the list L. For example if the 
# list L is 1->2->3->4->5 then the new list should be 5->4->3->2->1. The list L should remain unchanged.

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

	def create_reverse(self, list):	
		if self.start is None:
			return
	   	
		p = self.start
		list.insert_at_beginning(p.info)
		p = p.link

		while p is not None:
			list.insert_at_beginning(p.info)
			p = p.link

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

	list1.create_reverse(list2)

	print("List2 items :")
	list2.display()
