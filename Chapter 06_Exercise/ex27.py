# ex27.py : Write a recursive method that inputs a level number of a binary tree and returns the number of nodes at that level.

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
	
	def _nodes_at_level(self, p, level):
		if p is None:
			return 0

		if level==0:
			return 1

		return self._nodes_at_level(p.lchild,level-1) + self._nodes_at_level(p.rchild,level-1)

	def nodes_at_level(self, level):
		return self._nodes_at_level(self.root, level)

if __name__ == '__main__':
	bst = BinarySearchTree();

	# Create the Binary Search Tree
	bst.insert(80);
	bst.insert(70);
	bst.insert(65);
	bst.insert(75);
	bst.insert(90);
	bst.insert(85);
	bst.insert(95);

	print("Binary Search Tree is :");
	bst.display();
	print();

	level = 2
	print(f"Number of nodes at level {level} = {bst.nodes_at_level(level)}")
	print()
