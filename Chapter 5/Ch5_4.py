class Node:
    def __init__(self, data): 
        self.data = data  
        self.left = None  
        self.right = None 
        self.level = None 

    def __str__(self):
        return str(self.data) 

class BinarySearchTree:
    def __init__(self): 
        self.root = None

    def insert(self, val):  
        if self.root is None:
            self.root = Node(val)
        else:
            self._insert(self.root, val)
        return self.root

    def _insert(self, root, val):
        if val < root.data:
            if root.left is None:
                root.left = Node(val)
            else:
                self._insert(root.left, val)
        else:
            if root.right is None:
                root.right = Node(val)
            else:
                self._insert(root.right, val)

    def delete(self, root, data):
        if root is None:
            print("Error! Not Found DATA")
            return None
        if data < root.data:
            root.left = self.delete(root.left, data)
        elif data > root.data:
            root.right = self.delete(root.right, data)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            else:
                min_larger_node = self.findMin(root.right)
                root.data = min_larger_node.data
                root.right = self.delete(root.right, min_larger_node.data)
        return root

    def findMin(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

def printTree90(node, level=0):
    if node is not None:
        printTree90(node.right, level + 1)
        print('     ' * level, node)
        printTree90(node.left, level + 1)

tree = BinarySearchTree()
data = input("Enter Input : ").split(",")

for cmd in data:
    action, num = cmd.strip().split()
    num = int(num)

    if action == "i":
        print(f"insert {num}")
        root = tree.insert(num)
        printTree90(tree.root)
    elif action == "d":
        print(f"delete {num}")
        tree.root = tree.delete(tree.root, num)
        printTree90(tree.root)