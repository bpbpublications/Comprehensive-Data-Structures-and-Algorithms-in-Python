# ex11.py : Write a method for deleting all the nodes from a single linked list which have a value N.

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

	def delete_nodes(self, n):
		if self.start is None:
			return

		# Delete all the nodes that are at the beginning of the list and have value n
		while self.start is not None and self.start.info==n:
			self.start = self.start.link
		
		prev = p = self.start
		while p is not None:
			if p.info == n:
				prev.link = p.link
				p = prev.link
			else:
				prev = p
				p = p.link

if __name__ == '__main__':
	lst = SingleLinkedList()
	
	# Create the List
	lst.insert_at_beginning(45)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(35)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(10)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()

	n = 5
	lst.delete_nodes(5)

	print(f"List items after deleting the nodes having value {n}")
	lst.display()		
