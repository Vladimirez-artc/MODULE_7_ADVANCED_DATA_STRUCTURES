# Module 7 - Problem 3: Binary Search Tree from Scratch
# Duplicate keys are ignored during insertion.

class Node:
    def __init__(self, key):
        self.data = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.data:
            node.left = self._insert(node.left, key)
        elif key > node.data:
            node.right = self._insert(node.right, key)
        # Equal keys are ignored.
        return node

    def search(self, key):
        current = self.root
        while current is not None:
            if key == current.data:
                return True
            elif key < current.data:
                current = current.left
            else:
                current = current.right
        return False

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.data:
            node.left = self._delete(node.left, key)
        elif key > node.data:
            node.right = self._delete(node.right, key)
        else:
            # Node has no left child or has only a right child.
            if node.left is None:
                return node.right
            # Node has only a left child.
            if node.right is None:
                return node.left
            # Node has two children: use the inorder successor.
            successor = self._min_value_node(node.right)
            node.data = successor.data
            node.right = self._delete(node.right, successor.data)
        return node

    def inorder(self):
        result = []
        def visit(node):
            if node is None:
                return
            visit(node.left)
            result.append(node.data)
            visit(node.right)
        visit(self.root)
        return result

if __name__ == "__main__":
    bst = BST()
    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)

    print(bst.inorder())       # Line A
    print(bst.search(35))      # Line B
    print(bst.search(99))      # Line C

    bst.delete(20)             # Delete a leaf
    bst.delete(40)             # Delete a node with two children
    print(bst.inorder())       # Line D
