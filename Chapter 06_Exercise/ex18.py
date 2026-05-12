# ex18.py : Write a method that returns the total number of leaf nodes in a binary tree and displays the info part of each leaf node.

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
	
	def _leaf_nodes(self, p):
		if p is None:
			return

		if p.lchild is None and p.rchild is None:
			print(f"{p.info} ",end='')
		else:
			self._leaf_nodes(p.lchild)
			self._leaf_nodes(p.rchild)

	def leaf_nodes(self):
		self._leaf_nodes(self.root)
	
	def _count_leaf_nodes(self, p):
		if p is None:  
			return 0

		if p.lchild is None and p.rchild is None:
			return 1
		else:
			return self._count_leaf_nodes(p.lchild) +  self._count_leaf_nodes(p.rchild)

	def count_leaf_nodes(self):
		return self._count_leaf_nodes(self.root)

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

	print("Leaf nodes are :")
	bst.leaf_nodes()
	print()

	print(f"Total number of leaf nodes = {bst.count_leaf_nodes()}")
	print()
