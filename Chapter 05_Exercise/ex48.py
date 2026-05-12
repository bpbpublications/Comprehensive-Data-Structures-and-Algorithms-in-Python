# Ex48.java : Write a recursive method to create a copy of a single linked list.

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

	def _copy_list(self, start):
		if start == None:
			return None
		temp = Node(start.info)
		temp.link = self._copy_list(start.link)
		return temp
	
	def copy_list(self, list):
		if self.start == None:
			return

		list.start = self._copy_list(self.start)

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
