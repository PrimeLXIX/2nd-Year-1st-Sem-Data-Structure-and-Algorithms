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

    def pre_order(self, node, result):
        if node:
            result.append(node.val)
            self.pre_order(node.left, result)
            self.pre_order(node.right, result)

    def in_order(self, node, result):
        if node:
            self.in_order(node.left, result)
            result.append(node.val)
            self.in_order(node.right, result)

    def post_order(self, node, result):
        if node:
            self.post_order(node.left, result)
            self.post_order(node.right, result)
            result.append(node.val)

T = BST()
inp = input("Enter Input : ").split()

order = inp[-1]        
nums = []              
for i in inp[:-1]:     
    nums.append(int(i))

for i in nums:
    root = T.insert(i)

result = []
if order == "Inorder":
    T.in_order(root, result)
elif order == "Preorder":
    T.pre_order(root, result)
elif order == "Postorder":
    T.post_order(root, result)

print(*result)