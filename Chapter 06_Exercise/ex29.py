# ex29.py : Write a method that inputs a level and displays nodes on that level from left to right, right to left.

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

	# Displays nodes on a level from left to right
	def _display_level_left_to_right(self, p, level):
		if p is None:
			return

		if level == 0:
			print(f"{p.info} ",end='')

		self._display_level_left_to_right(p.lchild, level-1)
		self._display_level_left_to_right(p.rchild, level-1)

	def display_level_left_to_right(self, level):
		self._display_level_left_to_right(self.root,level)

	# Displays nodes on a level from right to left
	def _display_level_right_to_left(self, p, level):
		if p is None:
			return

		if level == 0:
			print(f"{p.info} ",end='')

		self._display_level_right_to_left(p.rchild, level-1)
		self._display_level_right_to_left(p.lchild, level-1)

	def display_level_right_to_left(self, level):
		self._display_level_right_to_left(self.root,level)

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

	level = 2
	print(f"Level {level} from left to right = ")
	bst.display_level_left_to_right(level)
	print()

	print(f"Level {level} from right to left = ")
	bst.display_level_right_to_left(level)
	print()
