# ex24.py : Write a method to delete alternate nodes (even numbered nodes) from a single linked list.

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

	def delete_alternate(self):
		if self.start is None:
			return
		
		prev = self.start
		p = self.start.link

		while prev is not None and  p is not None:
			prev.link = p.link

			prev = prev.link
			if prev is not None:
				p = prev.link

if __name__ == '__main__':
	list = SingleLinkedList()
	
	# Create the List
	list.insert_at_beginning(10)
	list.insert_at_beginning(9)
	list.insert_at_beginning(8)
	list.insert_at_beginning(7)
	list.insert_at_beginning(6)
	list.insert_at_beginning(5)
	list.insert_at_beginning(4)
	list.insert_at_beginning(3)
	list.insert_at_beginning(2)
	list.insert_at_beginning(1)

	print("List items :")
	list.display()

	list.delete_alternate()

	print("List items after deleting alternate nodes :")
	list.display()		
