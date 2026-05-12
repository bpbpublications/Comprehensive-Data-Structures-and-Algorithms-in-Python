# ex21.py : Write a method that displays all root to leaf paths in a binary tree.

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
	
	def _display_paths(self, p, path, n):
		if p is None:
			return

		path.append(p.info)
		
		if p.lchild is None and p.rchild is None:
			print(path)
		else:
			self._display_paths(p.lchild, path, n)
			self._display_paths(p.rchild, path, n)

	def display_paths(self):
		path = []
		self._display_paths(self.root, path, 0)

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

	print("Root to leaf nodes paths :")
	bst.display_paths()

