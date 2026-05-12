# ex47.py : Write a recursive function to check if two linked lists are identical. Two lists are identical if they have same 
# number of elements and the corresponding elements in both lists are same.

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

	def _is_identical(self, p1, p2):
			if p1==None and p2==None:
				return True
			if p1==None or p2==None:
				return False
			if p1.info != p2.info:
				return False

			return self._is_identical(p1.link, p2.link)

	def is_identical(self,list2):
		return self._is_identical(self.start, list2.start)

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()

	# Create the List
	list1.insert_at_beginning(50)
	list1.insert_at_beginning(40)
	list1.insert_at_beginning(30)
	list1.insert_at_beginning(20)
	list1.insert_at_beginning(10)

	# Create the List
	list2.insert_at_beginning(50)
	list2.insert_at_beginning(40)
	list2.insert_at_beginning(30)
	list2.insert_at_beginning(20)
	list2.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	print("List2 items :")
	list2.display()

	if list1.is_identical(list2):
		print("List1 and List2 are identical.")
	else:
		print("List1 and List2 are not identical.")
