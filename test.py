import numpy as np
import matplotlib.pyplot as plt
import random

from BST import *
from AVL import *
from RB import *

N = 4000
x = list(range(N))
random_keys = list(range(N))  
random.shuffle(random_keys)

lower_bound = []
upper_bound_AVL = []
upper_bound_RB = []

for i in range(N):
  lower_bound.append(np.log2(i + 1))
  upper_bound_AVL.append(1.44 * np.log2(i + 1) - 0.32)
  upper_bound_RB.append(2 * np.log2(i + 1))

def plot_linear_dependence_AVL():
  tree = AVL()
  y = []
  for i in range(N):
    y.append(AVLNode.get_height(tree.root))
    tree.insert(i)

  plt.plot(x, y, label = "Высота AVL дерева от кол-ва ключей(вставлялись по возрастанию)")
  plt.plot(x, lower_bound, label = "Минимальная оценка высоты AVL дерева")
  plt.plot(x, upper_bound_AVL, label = "Максимальная оценка высоты AVL дерева")
  plt.legend()
  plt.grid(True)
  plt.show()
def plot_linear_dependence_RB():
  tree = RB()
  y = []
  for i in range(N):
    y.append(RBNode.get_height(tree.root))
    tree.insert(i)

  plt.plot(x, y, label = "Высота красно-черного дерева от кол-ва ключей(вставлялись по возрастанию)")
  plt.plot(x, lower_bound, label = "Минимальная оценка высоты красно-черного дерева")
  plt.plot(x, upper_bound_RB, label = "Максимальная оценка высоты красно-черного дерева")
  plt.legend()
  plt.grid(True)
  plt.show()
def plot_shuffled_dependence_AVL():
  tree = AVL()
  y = []
  for i in range(N):
    y.append(AVLNode.get_height(tree.root))
    tree.insert(random_keys[i])

  plt.plot(x, y, label = "Высота AVL дерева от кол-ва ключей(вставлялись рандомно)")
  plt.plot(x, lower_bound, label = "Минимальная оценка высоты AVL дерева")
  plt.plot(x, upper_bound_AVL, label = "Максимальная оценка высоты AVL дерева")
  plt.legend()
  plt.grid(True)
  plt.show()
def plot_shuffled_dependence_RB():
  tree = RB()
  y = []
  for i in range(N):
    y.append(RBNode.get_height(tree.root))
    tree.insert(random_keys[i])

  plt.plot(x, y, label = "Высота красно-черного дерева от кол-ва ключей(вставлялись рандомно)")
  plt.plot(x, lower_bound, label = "Минимальная оценка высоты красно-черного дерева")
  plt.plot(x, upper_bound_RB, label = "Максимальная оценка высоты красно-черного дерева")
  plt.legend()
  plt.grid(True)
  plt.show()
def plot_shuffled_dependence_BST():
  tree = BST()
  y = []
  for i in range(N):
    y.append(Node.get_height(tree.root))
    tree.insert(random_keys[i])

  plt.plot(x, y, label = "Высота BST от кол-ва ключей(вставлялись рандомно)")
  plt.legend()
  plt.grid(True)
  plt.show()

plot_linear_dependence_AVL()
plot_shuffled_dependence_AVL()
plot_linear_dependence_RB()
plot_shuffled_dependence_RB()
plot_shuffled_dependence_BST()