class Tree:
  def __init__(self,value):
    self.value=value
    self.left=None
    self.right=None

  def insert(self,value):
    if value < self.value:
      if self.left is None:
        self.left=Tree(value)
      else:
        self.left.insert(value)
    elif value > self.value:
      if self.right is None:
        self.right=Tree(value)
      else:
        self.right.insert(value)


def inorder(node):
  if node is None:
    return
  inorder(node.left)
  print(node.value)
  inorder(node.right)

lt=[10, 6, 15, 3, 8, 12, 20]
root=Tree(lt[0])
for i in lt[1:]:
  root.insert(i)

inorder(root)


def search(node,value):
  if node is None:
    return False

  if node.value==value:
    return True
  elif value<node.value:
    return search(node.left,value)
  elif value>node.value:
    return search(node.right,value)

value=8
node=root
search(node,value)