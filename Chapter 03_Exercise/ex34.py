# ex34.py : Write a method to find whether a linked list is palindrome or not.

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

	def is_identical(self, list):
		p1 = self.start
		p2 = list.start

		while True:
			if p1 is None and p2 is None:
				return True

			if p1 is None or p2 is None:
				return False

			if p1.info != p2.info:
				return False

			p1 = p1.link
			p2 = p2.link

	def reverse(self):
		prev = None
		p = self.start

		while p is not None:
			next = p.link
			p.link = prev
			prev = p
			p = next
		self.start = prev

	def is_palindrome(self): 
		if self.start is None or self.start.link is None: # List empty or only one element
		   return True

		prevslow_p = slow_p = fast_p = self.start

		while fast_p.link is not None and fast_p.link.link is not None:
			prevslow_p = slow_p
			slow_p = slow_p.link
			fast_p = fast_p.link.link

		list2 = SingleLinkedList()

		list2.start = slow_p.link

		if fast_p.link is None: # odd number of elements in the list
			list2.reverse() #reverse the second half
			prevslow_p.link = None # node referred by prevslow_p is last node of first half, Middle element referred by slow_p will not be in any half
			result = self.is_identical(list2) # compare the first half and second half
			list2.reverse() # reverse second half to get the original order
			prevslow_p.link = slow_p # Join first half with the middle element
			slow_p.link = list2.start # Join middle element with the second half
		else: # even number of elements in the list
			list2.reverse() # reverse the second half
			slow_p.link = None # node referred by slowP is the last node of first half
			result = self.is_identical(list2) # compare the first half and second half
			list2.reverse() # reverse second half to get the original order
			slow_p.link = list2.start # Join first half and second half

		return result

if __name__ == '__main__':
	lst = SingleLinkedList()
	
	# Create the List
	lst.insert_at_beginning(10)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(40)
	lst.insert_at_beginning(30)
	lst.insert_at_beginning(20)
	lst.insert_at_beginning(10)

	print("List items :")
	lst.display()

	if lst.is_palindrome():
		print("List is palindrome.")
	else:
		print("List is not palindrome.")
