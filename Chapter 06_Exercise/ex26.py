# ex26.py : Write a method to check whether a binary tree is binary search tree or not.

import sys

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

	def _inorder(self, p):
		if p is None: # Base Case
			return
		self._inorder(p.lchild)
		print(f"{p.info} ",end='')
		self._inorder(p.rchild)

	def inorder(self):
		self._inorder(self.root)

	def _is_BST(self, p, min, max):
		if p is None:
			return True

		if p.info < min or p.info > max:
			return False

		return self._is_BST(p.lchild,min,p.info) and self._is_BST(p.rchild,p.info,max)

	def is_BST(self):
		return self._is_BST(self.root, -sys.maxsize - 1, sys.maxsize)

if __name__ == '__main__':
	bt1 = BinaryTree()
	bt2 = BinaryTree()

	# Create the Binary Tree
	bt1.root = Node(32)
	bt1.root.lchild = Node(23)
	bt1.root.rchild = Node(36)
	bt1.root.lchild.rchild = Node(25)
	bt1.root.rchild.lchild = Node(33)

	print("Binary Tree 1 :")
	bt1.display()
	print()
	print("Inorder :")
	bt1.inorder()
	print()

	bt2.root = Node(42)
	bt2.root.lchild = Node(60)
	bt2.root.rchild = Node(19)
	bt2.root.lchild.rchild = Node(36)
	bt2.root.rchild.lchild = Node(41)

	print("Binary Tree 2 :")
	bt2.display()
	print()
	print("Inorder :")
	bt2.inorder()
	print()
	
	if bt1.is_BST():
		print("Binary Tree 1 is a BST")
	else:
		print("Binary Tree 2 is not a BST")

	if bt2.is_BST():
		print("Binary Tree 2 is a BST")
	else:
		print("Binary Tree 2 is not a BST")
