from collections import deque

class AVLNode:
  def __init__(self, value, left = None, right = None):
    self.value = value
    self.left = left
    self.right = right
    self.height = 1

  @staticmethod
  def update_height(node):
    if node is None:
      return 0

    node.height = max(AVLNode.update_height(node.left), AVLNode.update_height(node.right)) + 1
    
    return node.height
  @staticmethod 
  def get_height(node):
    if node:
      return node.height

    return 0
  @staticmethod
  def get_balance(node):
    if node:
      return AVLNode.get_height(node.left) - AVLNode.get_height(node.right)

    return 0

  @staticmethod
  def right_rotate(node):
    y = node.left
    T2 = y.right

    y.right = node
    node.left = T2

    AVLNode.update_height(node)
    AVLNode.update_height(y)

    return y
  @staticmethod
  def left_rotate(node):
    y = node.right
    T2 = y.left

    y.left = node
    node.right = T2

    AVLNode.update_height(node)
    AVLNode.update_height(y)

    return y
  @staticmethod
  def rebalance(node):
    AVLNode.update_height(node)
    balance = AVLNode.get_balance(node)

    if balance > 1:
      if AVLNode.get_balance(node.left) < 0:
        node.left = AVLNode.left_rotate(node.left)

      return AVLNode.right_rotate(node)
    elif balance < -1:
      if AVLNode.get_balance(node.right) > 0:
        node.right = AVLNode.right_rotate(node.right)
      
      return AVLNode.left_rotate(node)

    return node 

class AVL:
  def __init__(self, root = None):
    if root:
      self.root = AVLNode(root)
    else:
      self.root = None
  # ----------------------- FIND --------------------------
  def find(self, value):
    current = self.root

    while current:
      if current.value == value:
        return current

      if value < current.value:
        current = current.left
      else:
        current = current.right
      
    return None
  def max(self):
    current = self.root
    if current is None:
      return None

    return self._max(current)
  def _max(self, node): 
    while True:
      if node.right is None:
        return node
      node = node.right
      
  def min(self):
    current = self.root
    if current is None:
      return None

    return self._min(current)
  def _min(self, node):
    while True:
      if node.left is None:
        return node
      node = node.left
  # -------------------------------------------------------


  # ---------------------- INSERT -------------------------
  def insert(self, value):
      self.root = self._insert(self.root, value)

  def _insert(self, node, value):
      if node is None:
          return AVLNode(value)

      if value < node.value:
          node.left = self._insert(node.left, value)
      elif value > node.value:
          node.right = self._insert(node.right, value)
      else:
          return node  

      return AVLNode.rebalance(node)
  # -------------------------------------------------------

  # ---------------------- DELETE -------------------------
  def delete(self, value):
    self.root = self._delete(self.root, value)
  def _delete(self, node, value):
    if node is None: 
      return node
    
    if value < node.value:
        node.left = self._delete(node.left, value)   
    elif value > node.value:
        node.right = self._delete(node.right, value) 
    else:
      # Found
      if node.left is None:
        return node.right
      elif node.right is None:
        return node.left

      temp = self._max(node.left)
      node.value = temp.value
      
      node.left = self._delete(node.left, temp.value)
    
    return AVLNode.rebalance(node)
  # -------------------------------------------------------

  # ---------------------- INORDER ------------------------
  def traverse_inorder(self): 
    result = []
    self._traverse_inorder(self.root, result)
    return result
  def _traverse_inorder(self, node, result):
    if not node:
      return
    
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
    if not node:
      return
    
    result.append(node.value) 
    self._traverse_preorder(node.left, result)
    self._traverse_preorder(node.right, result)
  # ---------------------------------------------------------

  # ---------------------- POSTORDER ------------------------
  def traverse_postorder(self): 
    result = []
    self._traverse_postorder(self.root, result)
    return result
  def _traverse_postorder(self, node, result):
    if not node:
      return
    
    self._traverse_postorder(node.left, result)
    self._traverse_postorder(node.right, result)
    result.append(node.value) 
  # ----------------------------------------------------------

  # ----------------- Breadth-first search -------------------
  def traverse_bfs(self):
    result = []
    self._traverse_bfs(self.root, 0, result)
    return result
    
  def _traverse_bfs(self, node, level, result):
    if node is None:
      return
    
    if len(result) == level:
      result.append([])
    result[level].append(node.value)
    
    if node.left:
      self._traverse_bfs(node.left, level + 1, result)
    if node.right:
      self._traverse_bfs(node.right, level + 1, result)

  # ----------------------------------------------------------