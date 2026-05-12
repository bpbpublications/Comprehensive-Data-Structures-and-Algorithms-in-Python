# ex12.py : Given a single linked list L1 which is sorted in ascending order, and another single linked list L2 which is not 
# sorted, write a method to print the elements of second list according to the first list.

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

	def print_list(self, list):
		i = 1
		p1 = self.start
		p2 = list.start
		
		if p1 is None or p2 is None:
			return
			
		while p1 is not None:
			while i < p1.info:
				p2 = p2.link
				if p2 is None:
					print(f"\nError : Less than {p1.info} elements")
					return
				i += 1
			print(f"{p2.info} ",end='')
			p1 = p1.link
		print()

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_beginning(8)
	list1.insert_at_beginning(7)
	list1.insert_at_beginning(5)
	list1.insert_at_beginning(2)
	list1.insert_at_beginning(1)

	# Create the List
	list2.insert_at_beginning(80)
	list2.insert_at_beginning(70)
	list2.insert_at_beginning(60)
	list2.insert_at_beginning(50)
	list2.insert_at_beginning(40)
	list2.insert_at_beginning(30)
	list2.insert_at_beginning(20)
	list2.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	print("List2 items :")
	list2.display()

	print("List2 items from list1 positions :")
	list1.print_list(list2)
