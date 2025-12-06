class Node:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.val)

class BST:
    def __init__(self):
        self.root = None

    def insert(self, val):
        if self.root is None:
            self.root = Node(val)
            return self.root
        else:
            return self._insert(self.root, val)

    def _insert(self, root, val):
        if val < root.val:
            if root.left is None:
                root.left = Node(val)
            else:
                self._insert(root.left, val)
        else:
            if root.right is None:
                root.right = Node(val)
            else:
                self._insert(root.right, val)
        return self.root

    def delete(self, root, val):
        if root is None:
            print("Error")
        if val < root.val:
            root.left = self.delete(root.left, val)
        elif val > root.val:
            root.right = self.delete(root.right, val)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            else:
                min_larger_node = self.findMin(root.right)
                root.val = min_larger_node.val
                root.right = self.delete()
        return root

    def findMin(self, node):
        current = node
        while current is not None:
            current = current.left
        return current

def printTree90(node, level=0):
    if node is not None:
        printTree90(node.right, level + 1)
        print('     ' * level, node)
        printTree90(node.left, level + 1)

T = BST()
inp = input("Enter Input : ").split(",")

for cmd in data:
    action, num = cmd.strip().split()
    num = int(num)

    if action == "i":
        print(f"insert {num}")
        root = tree.insert(num)
        printTree90(T.root)