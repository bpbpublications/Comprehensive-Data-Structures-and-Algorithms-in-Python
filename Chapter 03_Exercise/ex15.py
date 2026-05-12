# ex15.py : Write a program to move a node n positions forward in a single linked list.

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

	def move_node(self, node_data, n):
		if n <= 0:
			return

		r = p = self.start
		while p is not None:
			if p.info == node_data:
				break
			r = p
			p = p.link

		if p is None:
			print(f"{node_data} does not exist.")
			return
		
		q = p
		for i in range(1,n+1):
			if q.link is None:
				print(f"Cannot move {n} positions.")
				return
			q = q.link
		
		if p is not self.start:
			r.link = p.link
		else:
			self.start = self.start.link

		p.link = q.link
		q.link = p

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

	node_data = 30
	n = 4

	lst.move_node(node_data,n)

	print(f"List items after moving node data {node_data} for {n} positions.")
	lst.display()		
