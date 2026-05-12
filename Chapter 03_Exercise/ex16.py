# ex16.py : Write a method to delete a node from a single linked list. The only information we have is a reference to the node 
# that has to be deleted.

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

	def _delete_node(self, p):
		if p.link is None:	# If p refers to last node
			print("Can not delete last node")
			return

		p.info = p.link.info
		p.link = p.link.link

	def delete_node(self, node_data):
		p = self.start
		while p is not None:
			if node_data == p.info:
				break
			p = p.link

		if p is None:
			print("Node data {nodeData} does not exist.")
		else:
			self._delete_node(p)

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
	lst.delete_node(node_data)

	print(f"List items after deleting node with value {node_data}")
	lst.display()		
