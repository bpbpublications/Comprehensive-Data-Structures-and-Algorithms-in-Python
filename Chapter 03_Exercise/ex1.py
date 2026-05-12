# ex1.py : Write a method to count the number of occurrences of an element in a single linked list.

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

	def frequency(self,data):
		count = 0

		p = self.start
		while p is not None:
			if data == p.info:
				count += 1
			p = p.link

		return count

if __name__ == '__main__':
	lst = SingleLinkedList()
		
	# Create the List
	lst.insert_at_beginning(45)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(35)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(10)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(5)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()

	n = 5
	print(f"Frequency of {n} : {lst.frequency(n)}")
