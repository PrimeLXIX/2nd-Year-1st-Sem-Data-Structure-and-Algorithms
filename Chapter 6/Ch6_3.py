class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = self.right = None
        self.height = 1
    def __str__(self):
        return str(self.value)

class AVLTree:
    def __init__(self):
        self.root = None
    
    def find(self, node, target):
        if not node or node.value == target:
            return node
        return self.find(node.left if target < node.value else node.right, target)
    
    def node_height(self, node):
        return node.height if node else 0
    
    def balance_factor(self, node):
        return self.node_height(node.left) - self.node_height(node.right) if node else 0
    
    def rotate_left(self, node):
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        node.height = 1 + max(self.node_height(node.left), self.node_height(node.right))
        new_root.height = 1 + max(self.node_height(new_root.left), self.node_height(new_root.right))
        return new_root
    
    def rotate_right(self, node):
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        node.height = 1 + max(self.node_height(node.left), self.node_height(node.right))
        new_root.height = 1 + max(self.node_height(new_root.left), self.node_height(new_root.right))
        return new_root
    
    def add_node(self, node, key):
        if not node:
            return TreeNode(key)
        if key < node.value:
            node.left = self.add_node(node.left, key)
        elif key > node.value:
            node.right = self.add_node(node.right, key)
        else:
            return node
        
        node.height = 1 + max(self.node_height(node.left), self.node_height(node.right))
        balance = self.balance_factor(node)
        
        if balance > 1 and key < node.left.value:
            print('Right Right Rotation')
            return self.rotate_right(node)
        if balance < -1 and key > node.right.value:
            print('Left Left Rotation')
            return self.rotate_left(node)
        if balance > 1 and key > node.left.value:
            print('Left Right Rotation')
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        if balance < -1 and key < node.right.value:
            print('Right Left Rotation')
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        return node
    
    def in_order(self, node):
        if node:
            self.in_order(node.left)
            print(node.value, end=' ')
            self.in_order(node.right)
    
    def pre_order(self, node):
        if node:
            print(node.value, end=' ')
            self.pre_order(node.left)
            self.pre_order(node.right)
    
    def post_order(self, node):
        if node:
            self.post_order(node.left)
            self.post_order(node.right)
            print(node.value, end=' ')

def display_tree(node, level=0):
    if node is not None:
        display_tree(node.right, level + 1)
        print('     ' * level, node)
        display_tree(node.left, level + 1)

tree = AVLTree()
root = None
print(' *** AVL Tree Insert Element ***')
data = input("Enter Input : ").split()
for element in data:
    print("insert :", element)
    root = tree.add_node(root, int(element))
    display_tree(root)
    print("====================")