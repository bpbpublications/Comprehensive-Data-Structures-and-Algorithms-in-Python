# ex50.py : Write a recursive function to delete a node from a single linked list.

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

	def _delete_node(self, p, data):
		if p == None:
			return None

		if p.info == data:
			temp = p.link
			return temp

		p.link = self._delete_node(p.link, data)

		return p
	
	def delete_node(self, data):
		if not self.is_empty():
			self.start = self._delete_node(self.start, data)
		else:
			print("List is empty")

if __name__ == '__main__':
	lst = SingleLinkedList()

	# Create the List
	lst.insert_at_beginning(50)
	lst.insert_at_beginning(40)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()

	lst.delete_node(30)
	
	print("List items after deleting 30 :")
	lst.display()
