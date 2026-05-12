# ex23.py : Write a method to check whether two binary trees are identical or not. Two binary trees are identical or copies if 
# structure as well as data is same.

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
	
	def _is_identical(self, p1, p2):
		if p1 is None and p2 is None:
			return True

		if p1 is not None and p2 is not None and p1.info == p2.info:
			if self._is_identical(p1.lchild, p2.lchild) and self._is_identical(p1.rchild, p2.rchild):
				return True

		return False

	def is_identical(self, bst):
		return self._is_identical(self.root, bst.root)

if __name__ == '__main__':
	bst1 = BinarySearchTree()
	bst2 = BinarySearchTree()
	bst3 = BinarySearchTree()

	# Create the Binary Search Tree
	bst1.insert(6)
	bst1.insert(3)
	bst1.insert(8)
	bst1.insert(7)
	bst1.insert(1)
	bst1.insert(4)

	bst2.insert(16)
	bst2.insert(13)
	bst2.insert(18)
	bst2.insert(17)
	bst2.insert(11)
	bst2.insert(14)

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

	if bst1.is_identical(bst2):
		print("Tree 1 and 2 are identical")
	else:
		print("Tree 1 and 2 are not identical")

	if bst2.is_identical(bst3):
		print("Tree 2 and 3 are identical")
	else:
		print("Tree 2 and 3 are not identical")
