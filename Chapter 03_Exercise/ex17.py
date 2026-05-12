# ex17.py : Write methods to insert a node just before and just after a node referred by a variable p, without using a variable refering to start.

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

	def _insert_after(self, p, data):
		temp = Node(data)
		temp.link = p.link
		p.link = temp

	def _insert_before(self, p, data):
		temp = Node(p.info)
		temp.link = p.link
		p.link = temp
		p.info = data

	def insert_after_before(self, node_data, data):
		p = self.start
		while p is not None:
			if node_data == p.info:
				break
			p = p.link

		if p is None:
			print("Node data {nodeData} does not exist.")
		else:
			self._insert_after(p,data)
			self._insert_before(p,data)

if __name__ == '__main__':
	lst = SingleLinkedList()
	
	# Create the List
	lst.insert_at_beginning(80)
	lst.insert_at_beginning(70)
	lst.insert_at_beginning(60)
	lst.insert_at_beginning(50)
	lst.insert_at_beginning(40)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()

	node_data = 50
	data = 45
	lst.insert_after_before(node_data,data)

	print(f"List items after inserting after, before {node_data} node value {data}")
	lst.display()		
