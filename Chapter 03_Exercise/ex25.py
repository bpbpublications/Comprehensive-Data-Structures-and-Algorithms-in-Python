# ex25.java : Write a method to get the nth node from the end of a single linked list, without counting the elements or reversing 
# the list.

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

	def get_nth_node(self, n):
		if self.start is None:
			raise Exception("List is empty.")

		p1 = p2 = self.start

		for i in range(n): # Move p1 n times
			if p1 is None:
				raise Exception("List is smaller.")
			p1 = p1.link
	  
		while p1 is not None: # Move both till p1 becomes None
			p1 = p1.link
			p2 = p2.link

		return p2.info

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

	n = 4
	try:
		print(f"Node number {n} from end of list : {lst.get_nth_node(n)}")
	except Exception as e:
		print(e)
