# ex19.py : Write a method to find the length of shortest path from root to a leaf node. 
# This length is also known as minimum height of the binary tree.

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
	
	def _min_height(self, p):
		if p is None: # Base Case
			return 0 
		
		hleft = self._min_height(p.lchild)
		hright = self._min_height(p.rchild)
		
		if hleft==0 and hright!=0:
			return 1 + hright
		if hright==0 and hleft!=0:
			return 1 + hleft
		
		if hleft < hright:
			return 1 + hleft
		else:
			return 1 + hright

	def min_height(self):
		return self._min_height(self.root)

if __name__ == '__main__':
	bst = BinarySearchTree()

	# Create the Binary Search Tree
	bst.insert(80)
	bst.insert(70)
	bst.insert(65)
	bst.insert(75)
	bst.insert(90)
	bst.insert(85)
	bst.insert(60)

	print("Binary Search Tree is :")
	bst.display()
	print()

	print(f"Minimum height = {bst.min_height()}")
	print()
