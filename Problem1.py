# Module 7 - Problem 1: Binary Tree Traversals
from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Build the tree from the activity.
root = Node(15)
root.left = Node(10)
root.right = Node(25)
root.left.left = Node(4)
root.left.right = Node(12)
root.right.left = Node(20)
root.right.right = Node(30)
root.left.left.left = Node(2)
root.left.left.right = Node(6)

def inorder(node, result):
    if node is None:
        return
    inorder(node.left, result)
    result.append(node.data)
    inorder(node.right, result)

def preorder(node, result):
    if node is None:
        return
    result.append(node.data)
    preorder(node.left, result)
    preorder(node.right, result)

def postorder(node, result):
    if node is None:
        return
    postorder(node.left, result)
    postorder(node.right, result)
    result.append(node.data)

def level_order(node):
    result = []
    if node is None:
        return result
    queue = deque([node])
    while queue:
        current = queue.popleft()
        result.append(current.data)
        if current.left is not None:
            queue.append(current.left)
        if current.right is not None:
            queue.append(current.right)
    return result

inorder_result = []
preorder_result = []
postorder_result = []

inorder(root, inorder_result)
preorder(root, preorder_result)
postorder(root, postorder_result)

print("Inorder:    ", *inorder_result)
print("Preorder:   ", *preorder_result)
print("Postorder:  ", *postorder_result)
print("Level-order:", *level_order(root))
