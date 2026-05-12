# ex31.py : Write a method to find the merge point (intersection point) of two single linked list.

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

	def set_merge_point(self, list):
		list.start = self.start

	def intersection_point(self, list):
		len1 = 0
		len2 = 0
		
		p = self.start
		while p is not None: # Find length of first list
			len1 += 1
			p = p.link

		p = list.start
		while p is not None: # Find length of second list
			len2 += 1
			p = p.link
		
		p = self.start
		q = list.start
			
		if len1 > len2: #If first list is longer
			d = len1-len2
			for i in range(1,d+1):
				p = p.link
		elif len1 < len2: #If second list is longer
			d = len2-len1
			for i in range(1,d+1):
				q = q.link

		while p is not None and q is not None:
			if p == q:
				break	# Merge point found
			p = p.link
			q = q.link

		return p.info

if __name__ == '__main__':
	list1 = SingleLinkedList()
	list2 = SingleLinkedList()
	
	# Create the List1
	list1.insert_at_beginning(80)
	list1.insert_at_beginning(70)
	list1.insert_at_beginning(60)
	list1.insert_at_beginning(50)

	list1.set_merge_point(list2)

	list1.insert_at_beginning(40)
	list1.insert_at_beginning(30)
	list1.insert_at_beginning(20)
	list1.insert_at_beginning(10)

	print("List1 items :")
	list1.display()

	# Create the List2
	list2.insert_at_beginning(35)
	list2.insert_at_beginning(25)

	print("List2 items :")
	list2.display()

	print(f"Merge point of List1 and List2 is : {list1.intersection_point(list2)}")
