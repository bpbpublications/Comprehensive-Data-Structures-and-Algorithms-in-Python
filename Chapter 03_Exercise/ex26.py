# ex26.py : Write a method to find out the middle node of a single linked list without counting all the elements of the list.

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

	def find_middle(self):
		if self.start.link is None: # only one node
			return self.start.info

		slow = fast = self.start
		
		# while fast is not None and fast.link is not None: #this condition gives (n/2+1)th as the middle node in case of even nodes
		while fast.link is not None and fast.link.link is not None: # this condition gives (n/2)th as the middle node in case of even nodes
			slow = slow.link
			fast = fast.link.link

		return slow.info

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

	print(f"Middle node is : {lst.find_middle()}")		
