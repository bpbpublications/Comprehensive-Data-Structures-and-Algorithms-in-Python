# ex32.py : Write a method to add two numbers represented by doubly linked lists.

class Node:
	def __init__(self,value):
		self.info = value 
		self.prev = None
		self.next = None

class DoublyLinkedList:
	def __init__(self):
		self.start = None

	def is_empty(self):
		return self.start == None
	
	def insert_at_beginning(self, data):
		temp = Node(data)
		if not self.is_empty():
			temp.next = self.start
			self.start.prev = temp

		self.start = temp	
	
	def insert_at_end(self, data):
		temp = Node(data)

		if self.is_empty():
			self.start = temp
		else:
			p = self.start
			while p.next is not None:
				p = p.next

			p.next = temp
			temp.prev = p
	
	def display(self):
		if not self.is_empty():
			p = self.start
			while p is not None:
				print(f"{p.info} ",end='')
				p = p.next
			print()
		else:
			print("List is empty")

	def create_list(self, str):
		i = len(str)-1

		while i != -1:
			num = ord(str[i])-48;
			self.insert_at_end(num)
			i -= 1

	def display_number(self):
		if self.start is None:
			print("List is empty")
			return

		p = self.start
		while p.next is not None:
			p = p.next
		
		while p is not None:
			print(p.info,end='')
			p = p.prev
		print()

	def add_number_list(self, list2, list3):
		num = 0
		carry = 0
		p = self.start
		q = list2.start
		
		while p is not None and q is not None:
			total = p.info + q.info + carry
			num = total % 10
			carry = total // 10

			list3.insert_at_end(num)

			p = p.next
			q = q.next

		while p is not None:
			total = p.info + carry
			num = total % 10
			carry = total // 10

			list3.insert_at_end(num)

			p = p.next
		
		while q is not None:
			total = q.info + carry
			num = total % 10
			carry = total // 10

			list3.insert_at_end(num)

			q = q.next

		if carry == 1:
			list3.insert_at_end(num)

if __name__ == '__main__':
	list1 = DoublyLinkedList()
	list2 = DoublyLinkedList()
	list3 = DoublyLinkedList()
	
	# Create the List
	str1 = "5468132"
	list1.create_list(str1)

	print("List1 :")
	list1.display()
	print("List1 number :")
	list1.display_number()

	# Create the List
	str2 = "1"
	list2.create_list(str2)

	print("List2 :")
	list2.display()
	print("List2 number :")
	list2.display_number()

	list1.add_number_list(list2,list3)

	print("List3 :")
	list3.display()
	print("List3 number :")
	list3.display_number()
