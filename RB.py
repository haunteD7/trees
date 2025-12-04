from collections import deque
from enum import Enum

class Color(Enum):
  Red = 0
  Black = 1

class RBNode:
  def __init__(self, value, parent=None, left=None, right=None):
    self.value = value
    self.left = left
    self.right = right
    self.parent = parent
    self.color = Color.Red
  
  @staticmethod
  def get_height(node):
    if node is None or node is RBNode(None):
        return 0
    return 1 + max(RBNode.get_height(node.left), RBNode.get_height(node.right))

  @staticmethod
  def is_red(node):
    return node is not None and node.color == Color.Red

  @staticmethod
  def is_black(node):
    return node is None or node.color == Color.Black


class RB:
  def __init__(self, root=None):
    self.NIL = RBNode(None)
    self.NIL.color = Color.Black
    self.root = self.NIL

    if root is not None:
      self.insert(root)

  # ----------------------- FIND --------------------------
  def find(self, value):
    current = self.root

    while current != self.outer:
      if current.value == value:
        return current
      if value < current.value:
        current = current.left
      else:
        current = current.right
    return None

  def max(self):
    if self.root == self.NIL:
      return None
    return self._max(self.root).value

  def _max(self, node):
    while node.right != self.NIL:
      node = node.right
    return node

  def min(self):
    if self.root == self.NIL:
      return None
    return self._min(self.root).value

  def _min(self, node):
    while node.left != self.NIL:
      node = node.left
    return node
  # -------------------------------------------------------

  # ---------------------- INSERT -------------------------
  def insert(self, value):
    new_node = RBNode(value)
    new_node.left = self.NIL
    new_node.right = self.NIL

    parent = None
    current = self.root

    while current != self.NIL:
      parent = current
      if new_node.value < current.value:
        current = current.left
      else:
        current = current.right

    new_node.parent = parent

    if parent is None:
      self.root = new_node
    elif new_node.value < parent.value:
      parent.left = new_node
    else:
      parent.right = new_node

    if new_node.parent is None:
      new_node.color = Color.Black
      return

    if new_node.parent.parent is None:
      return

    self._fix_insert(new_node)

  def _fix_insert(self, node):
    while node != self.root and node.parent.color == Color.Red:
      if node.parent == node.parent.parent.left:
        # Left case scenario
        uncle = node.parent.parent.right

        # Uncle is red
        if uncle.color == Color.Red:
          node.parent.color = Color.Black
          uncle.color = Color.Black
          node.parent.parent.color = Color.Red
          node = node.parent.parent
        else:
          # Uncle is black, node is right (inner)
          if node == node.parent.right:
            node = node.parent
            self._left_rotate(node)

          # Uncle is black, node is left (outer)
          node.parent.color = Color.Black
          node.parent.parent.color = Color.Red
          self._right_rotate(node.parent.parent)
      else:
        # Right case scenario
        uncle = node.parent.parent.left

        # Uncle is red
        if uncle.color == Color.Red:
          node.parent.color = Color.Black
          uncle.color = Color.Black
          node.parent.parent.color = Color.Red
          node = node.parent.parent
        else:
          # Uncle is black, node is left (inner)
          if node == node.parent.left:
            node = node.parent
            self._right_rotate(node)

          # Uncle is black, node is left (outer)
          node.parent.color = Color.Black
          node.parent.parent.color = Color.Red
          self._left_rotate(node.parent.parent)

      if node == self.root:
        break

    self.root.color = Color.Black

  def _left_rotate(self, x):
    y = x.right
    x.right = y.left

    if y.left != self.NIL:
      y.left.parent = x

    y.parent = x.parent

    if x.parent is None:
      self.root = y
    elif x == x.parent.left:
      x.parent.left = y
    else:
      x.parent.right = y

    y.left = x
    x.parent = y

  def _right_rotate(self, x):
    y = x.left
    x.left = y.right

    if y.right != self.NIL:
      y.right.parent = x

    y.parent = x.parent

    if x.parent is None:
      self.root = y
    elif x == x.parent.right:
      x.parent.right = y
    else:
      x.parent.left = y

    y.right = x
    x.parent = y
  # -------------------------------------------------------

  # ---------------------- DELETE -------------------------
  def delete(self, value):
    node = self.find(value)
    if node is None or node == self.NIL:
      return

    self._delete(node)

  def _delete(self, node):
    y = node
    y_original_color = y.color

    if node.left == self.NIL:
      # Only right child
      x = node.right
      self._transplant(node, node.right)
    elif node.right == self.NIL:
      # Only left child
      x = node.left
      self._transplant(node, node.left)
    else:
      # Both children
      y = self._min(node.right)
      y_original_color = y.color

      x = y.right # Node that will replace successor

      if y.parent == node:
        # If successor is a child of deleting node
        x.parent = y
      else:
        # Replacing successor
        self._transplant(y, y.right)
        y.right = node.right
        y.right.parent = y

      # Place successor x
      self._transplant(node, y)
      y.left = node.left
      y.left.parent = y
      y.color = node.color

    # Balancing if deleted node was black
    if y_original_color == Color.Black:
      self._fix_delete(x)

  def _transplant(self, u, v):
    if u.parent is None:
      self.root = v
    elif u == u.parent.left:
      u.parent.left = v
    else:
      u.parent.right = v

    v.parent = u.parent

  def _fix_delete(self, x):
    while x != self.root and x.color == Color.Black:
      # Left case
      if x == x.parent.left:
        sibling = x.parent.right

        # Sibling is red
        if sibling.color == Color.Red:
          sibling.color = Color.Black
          x.parent.color = Color.Red
          self._left_rotate(x.parent)
          sibling = x.parent.right

        # Siblings children are red
        if sibling.left.color == Color.Black and sibling.right.color == Color.Black:
          sibling.color = Color.Red
          x = x.parent # Lift problem higher
        else:
          # Right child of a sibling is red
          if sibling.right.color == Color.Black:
            sibling.left.color = Color.Black
            sibling.color = Color.Red
            self._right_rotate(sibling) 
            sibling = x.parent.right

          # Right child of a sibling is red
          sibling.color = x.parent.color
          x.parent.color = Color.Black
          sibling.right.color = Color.Black
          self._left_rotate(x.parent)
          x = self.root # Finish
      # Right case
      else:
        sibling = x.parent.left

        if sibling.color == Color.Red:
          sibling.color = Color.Black
          x.parent.color = Color.Red
          self._right_rotate(x.parent)
          sibling = x.parent.left
        if sibling.right.color == Color.Black and sibling.left.color == Color.Black:
          sibling.color = Color.Red
          x = x.parent
        else:
          if sibling.left.color == Color.Black:
            sibling.right.color = Color.Black
            sibling.color = Color.Red
            self._left_rotate(sibling)
            sibling = x.parent.left

          sibling.color = x.parent.color
          x.parent.color = Color.Black
          sibling.left.color = Color.Black
          self._right_rotate(x.parent)
          x = self.root

    x.color = Color.Black
  # -------------------------------------------------------

  # ---------------------- INORDER ------------------------
  def traverse_inorder(self):
    result = []
    self._traverse_inorder(self.root, result)
    return result

  def _traverse_inorder(self, node, result):
    if node != self.NIL:
      self._traverse_inorder(node.left, result)
      result.append(node.value)
      self._traverse_inorder(node.right, result)
  # --------------------------------------------------------

  # ---------------------- PREORDER ------------------------
  def traverse_preorder(self):
    result = []
    self._traverse_preorder(self.root, result)
    return result

  def _traverse_preorder(self, node, result):
    if node != self.NIL:
      result.append(node.value)
      self._traverse_preorder(node.left, result)
      self._traverse_preorder(node.right, result)
  # --------------------------------------------------------

  # ---------------------- POSTORDER -----------------------
  def traverse_postorder(self):
    result = []
    self._traverse_postorder(self.root, result)
    return result

  def _traverse_postorder(self, node, result):
    if node != self.NIL:
      self._traverse_postorder(node.left, result)
      self._traverse_postorder(node.right, result)
      result.append(node.value)
  # --------------------------------------------------------

  # ----------------- Breadth-first search -----------------
  def traverse_bfs(self):
    result = []
    if self.root == self.NIL:
      return result

    queue = deque([self.root])

    while queue:
      level_size = len(queue)
      level = []

      for _ in range(level_size):
        node = queue.popleft()
        level.append(node.value)

        if node.left != self.NIL:
          queue.append(node.left)
        if node.right != self.NIL:
          queue.append(node.right)

      result.append(level)

    return result
  # -------------------------------------------------------
