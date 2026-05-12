# ex22.py : Given a list L1, delete all the nodes having negative numbers in info part and insert them into list L2 and all the 
# nodes having positive numbers into list L3. No new nodes should be allocated.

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

	def positive_negative_list(self, list2, list3):
		p1 = self.start
		p2 = list2.start
		p3 = list3.start

		while p1 is not None:
			if p1.info < 0: #Insert in negative number list
				if list2.start is None:
					p2 = list2.start = p1
				else:
					p2.link = p1
					p2 = p2.link
			else:	# Insert in positive number list
				if list3.start is None:
					p3 = list3.start = p1
				else:
					p3.link = p1
					p3 = p3.link
			p1 = p1.link

		if p2 is not None:
			p2.link = None
		if p3 is not None:
			p3.link = None
		start = None

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	list3 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_beginning(95)
	list1.insert_at_beginning(-90)
	list1.insert_at_beginning(80)
	list1.insert_at_beginning(70)
	list1.insert_at_beginning(-60)
	list1.insert_at_beginning(50)
	list1.insert_at_beginning(40)
	list1.insert_at_beginning(-30)
	list1.insert_at_beginning(-20)
	list1.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	list1.positive_negative_list(list2,list3)

	print("Negative number list items :")
	list2.display()

	print("Positive number list items :")
	list3.display()		
