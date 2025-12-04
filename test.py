import numpy as np
import matplotlib.pyplot as plt
import random

from BST import *
from AVL import *
from RB import *

arr = list(range(1, 4000))  

avl_linear = AVL()
keys_nums = []
heights = []
for i in range(len(arr)):
  keys_nums.append(i)
  heights.append(Node.get_height(avl_linear.root))
  avl_linear.insert(arr[i])

plt.plot(keys_nums, heights)
plt.xlabel("Number of keys")
plt.ylabel("Height")
plt.title("Height from number of keys(linear increasing) for AVL tree")
plt.grid(True)
plt.show()

rb_linear = RB()
keys_nums = []
heights = []
for i in range(len(arr)):
  keys_nums.append(i)
  heights.append(Node.get_height(rb_linear.root))
  rb_linear.insert(arr[i])

plt.plot(keys_nums, heights)
plt.xlabel("Number of keys")
plt.ylabel("Height")
plt.title("Height from number of keys(linear increasing) for RB tree")
plt.grid(True)
plt.show()

random.shuffle(arr)

bst = BST()
keys_nums = []
heights = []
for i in range(len(arr)):
  keys_nums.append(i)
  heights.append(Node.get_height(bst.root))
  bst.insert(arr[i])

plt.plot(keys_nums, heights)
plt.xlabel("Number of keys")
plt.ylabel("Height")
plt.title("Height from number of keys(shuffled) for BST")
plt.grid(True)
plt.show()

avl_linear = AVL()
keys_nums = []
heights = []
for i in range(len(arr)):
  keys_nums.append(i)
  heights.append(Node.get_height(avl_linear.root))
  avl_linear.insert(arr[i])

plt.plot(keys_nums, heights)
plt.xlabel("Number of keys")
plt.ylabel("Height")
plt.title("Height from number of keys(shuffled) for AVL tree")
plt.grid(True)
plt.show()

rb_linear = RB()
keys_nums = []
heights = []
for i in range(len(arr)):
  keys_nums.append(i)
  heights.append(Node.get_height(rb_linear.root))
  rb_linear.insert(arr[i])

plt.plot(keys_nums, heights)
plt.xlabel("Number of keys")
plt.ylabel("Height")
plt.title("Height from number of keys(shuffled) for RB tree")
plt.grid(True)
plt.show()