# ex25.py : Write a method to find whether two binary trees are mirror image of each other or not.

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

	def _is_mirror_image(self, p):
		self._swap_children(self.root)

		if self._is_identical(self.root, p):
			flag = True
		else:
			flag = False

		self._swap_children(self.root)

		return flag

	def is_mirror_image(self, bt):
		return self._is_mirror_image(bt.root)

	def _is_identical(self, p1, p2):
		if p1 is None and p2 is None:
			return True

		if p1 is not None and p2 is not None and p1.info == p2.info:
			if self._is_identical(p1.lchild, p2.lchild) and self._is_identical(p1.rchild, p2.rchild):
				return True

		return False

	def _swap_children(self, p):
		if p is None:
			return

		self._swap_children(p.lchild)
		self._swap_children(p.rchild)

		p.lchild,p.rchild = p.rchild,p.lchild

if __name__ == '__main__':
	bt1 = BinaryTree()
	bt2 = BinaryTree()
	bt3 = BinaryTree()

	# Create the Binary Tree
	bt1.root = Node(32)
	bt1.root.lchild = Node(23)
	bt1.root.rchild = Node(13)
	bt1.root.lchild.rchild = Node(45)
	bt1.root.rchild.lchild = Node(48)

	print("Binary Tree 1 :")
	bt1.display()
	print()

	bt2.root = Node(42)
	bt2.root.lchild = Node(60)
	bt2.root.rchild = Node(19)
	bt2.root.lchild.rchild = Node(36)
	bt2.root.rchild.lchild = Node(41)

	print("Binary Tree 2 :")
	bt2.display()
	print()
	
	bt3.root = Node(32)
	bt3.root.lchild = Node(13)
	bt3.root.rchild = Node(23)
	bt3.root.lchild.rchild = Node(48)
	bt3.root.rchild.lchild = Node(45)

	print("Binary Tree 3 :")
	bt3.display()
	print()

	if bt1.is_mirror_image(bt2):
		print("Binary Tree 1 is mirror image of Binary Tree 2")
	else:
		print("Binary Tree 1 is not mirror image of Binary Tree 2")

	if bt1.is_mirror_image(bt3):
		print("Binary Tree 1 is mirror image of Binary Tree 3")
	else:
		print("Binary Tree 1 is not mirror image of Binary Tree 3")
