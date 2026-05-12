# ex28.py : Write a method to split a single linked list into two lists at a node containing the given information.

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

	def split(self, node_data, list):
		p = self.start
		
		while p is not None:
			if p.info == node_data:
				break
			p = p.link

		if p is None:
			print(f"{node_data} is not in the list.")
			return

		list.start = p.link
		p.link = None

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

	node_data = 30
	list1.split(node_data, list2)

	print("After splitting list1 items :")
	list1.display()

	print("List2 items :")
	list2.display()		
