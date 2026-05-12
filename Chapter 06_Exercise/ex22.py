# ex22.py : Two binary trees are similar if their structure is same. Write a method to check whether two binary trees are similar or not.

class Node:
	def __init__(self,key):
		self.info = key 
		self.lchild = None
		self.rchild = None

class BinarySearchTree:
	def __init__(self):
			self.root = None

	# Non Recursive insertion
	def insert(self, key):
		parent = None
		p = self.root

		while p is not None:
			parent = p

			if key < p.info:
				p = p.lchild
			elif key > p.info:
				p = p.rchild
			else:
				print(f"{key} is already there")
				return

		temp = Node(key)

		if parent is None:
			self.root = temp
		elif key < parent.info:
			parent.lchild = temp
		else:
			parent.rchild = temp

	def _display(self, p, level):
		if p is None:
			return

		self._display(p.rchild, level+1)
		print()

		for i in range(0,level):
			print("    ", end='')
		print(p.info, end='')

		self._display(p.lchild, level+1)

	def display(self):
		self._display(self.root, 0)
	
	def _is_similar(self, p1, p2):
		if p1 is None and p2 is None:
			return True

		if p1 is not None and p2 is not None:
			if self._is_similar(p1.lchild, p2.lchild) and self._is_similar(p1.rchild, p2.rchild):
				return True

		return False

	def is_similar(self, bst):
		return self._is_similar(self.root, bst.root);

if __name__ == '__main__':
	bst1 = BinarySearchTree()
	bst2 = BinarySearchTree()
	bst3 = BinarySearchTree()

	# Create the Binary Search Tree
	bst1.insert(10)
	bst1.insert(2)
	bst1.insert(9)
	bst1.insert(5)

	bst2.insert(6)
	bst2.insert(3)
	bst2.insert(8)
	bst2.insert(7)
	bst2.insert(1)
	bst2.insert(4)

	bst3.insert(16)
	bst3.insert(13)
	bst3.insert(18)
	bst3.insert(17)
	bst3.insert(11)
	bst3.insert(14)

	print("Binary Search Tree 1 :")
	bst1.display()
	print()

	print("Binary Search Tree 2 :")
	bst2.display()
	print()

	print("Binary Search Tree 3 :")
	bst3.display()
	print()

	if bst1.is_similar(bst2):
		print("Tree 1 and 2 are similar")
	else:
		print("Tree 1 and 2 are not similar")

	if bst2.is_similar(bst3):
		print("Tree 2 and 3 are similar")
	else:
		print("Tree 2 and 3 are not similar")
