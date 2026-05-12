# ex36.py : Write a method to check whether a BST is AVL tree or not.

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

	def _height(self, p):
		if p is None: # Base case
			return 0

		hleft = self._height(p.lchild)
		hright = self._height(p.rchild)

		if hleft > hright:
			return 1+hleft
		else:
			return 1+hright

	def _is_AVL(self, p):
		if p is None:
			return True

		heightLeft = self._height(p.lchild)
		heightRight = self._height(p.rchild)
		diff = heightLeft-heightRight if heightLeft > heightRight else heightRight-heightLeft

		if diff<=1 and self._is_AVL(p.lchild) and self._is_AVL(p.rchild):
			return True

		return False

	def is_AVL(self):
		return self._is_AVL(self.root)

if __name__ == '__main__':
	bst = BinarySearchTree()

	# Create the Binary Search Tree
	bst.insert(80)
	bst.insert(70)
	bst.insert(65)
	bst.insert(75)
	bst.insert(90)
	bst.insert(85)
	bst.insert(95)

	print("Binary Search Tree is :")
	bst.display()
	print()

	if bst.is_AVL():
		print("BST is an AVL tree")
	else:
		print("BST is not an AVL tree")
