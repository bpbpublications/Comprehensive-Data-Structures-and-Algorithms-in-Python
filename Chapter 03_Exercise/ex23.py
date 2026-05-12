# ex23.py : Given a linked list L1, create two linked lists one having the even numbers of L1 and the other having the odd numbers 
# of L1. Do not change the list L1.

class Node:
	def __init__(self,value):
		self.info = value 
		self.link = None

class SingleLinkedList:
	def __init__(self):
		self.start = None	

	def is_empty(self):
		return (self.start == None)
	
	def insert_at_end(self, data):
		temp = Node(data)

		if self.is_empty():
			self.start = temp
		else:
			p = self.start
			while p.link is not None:
				p = p.link

			p.link = temp
	
	def display(self):
		if not self.is_empty():
			p = self.start 
			while p is not None:
				print(f"{p.info} ",end='')
				p = p.link
			print()
		else:			
			print("List is empty")

	def even_odd_list(self, list2, list3):
		p1 = self.start

		while p1 is not None:
			if p1.info%2 == 0: # Insert in even number list
				list2.insert_at_end(p1.info)
			else:	# Insert in odd number list
				list3.insert_at_end(p1.info)

			p1 = p1.link

		self.start = None

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	list3 = SingleLinkedList()
	
	# Create the List
	list1.insert_at_end(1)
	list1.insert_at_end(3)
	list1.insert_at_end(4)
	list1.insert_at_end(5)
	list1.insert_at_end(6)
	list1.insert_at_end(8)
	list1.insert_at_end(9)
	list1.insert_at_end(11)
	list1.insert_at_end(12)
	list1.insert_at_end(14)

	print("List1 items :")
	list1.display()

	list1.even_odd_list(list2,list3)

	print("Even number list items :")
	list2.display()

	print("Odd number list items :")
	list3.display()		
