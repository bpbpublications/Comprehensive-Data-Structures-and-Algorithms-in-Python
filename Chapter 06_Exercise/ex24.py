# ex24.py : Write a method to swap right and left children of a binary tree i.e. all right children become left children and 
# vice versa. The new tree is the mirror image of the original tree.

class Node:
	def __init__(self,key):
		self.info = key 
		self.lchild = None
		self.rchild = None

class BinaryTree:
	def __init__(self):
			self.root = None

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

	def _swap_children(self, p):
		if p is None:
			return

		self._swap_children(p.lchild)
		self._swap_children(p.rchild)

		p.lchild,p.rchild = p.rchild,p.lchild
	
	def swap_children(self):
		self._swap_children(self.root)

if __name__ == '__main__':
	bt = BinaryTree()

	# Create the Binary Tree
	bt.root = Node(32)
	bt.root.lchild = Node(43)
	bt.root.rchild = Node(25)
	bt.root.rchild.lchild = Node(65)
	bt.root.rchild.rchild = Node(14)
	bt.root.lchild.rchild = Node(16)

	print("Binary Tree :")
	bt.display()
	print()

	bt.swap_children()

	print("After swap right and left, Binary Tree :")
	bt.display()
	print()
