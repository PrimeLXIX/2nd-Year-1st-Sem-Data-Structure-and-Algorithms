class TreeNode:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.val)

A = TreeNode(10)
B = TreeNode(4)
C = TreeNode(20)
D = TreeNode(1)
#E = TreeNode(5)
#F = TreeNode(10)

A.left = B
A.right = C
B.left = D
#B.right = E
#C.left = F

print(A)

def pre_order(node):
    if not node:
        return 
    
    print(node)
    pre_order(node.left)
    pre_order(node.right)

pre_order(A)
print("")

def in_order(node):
    if not node:
        return 
    
    in_order(node.left)
    print(node)
    in_order(node.right)

in_order(A)
print("")

def pre_order_iterative(node):
    stack = [node]

    while stack:
        node = stack.pop()
        print(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

pre_order_iterative(A)
print("")

from collections import deque

def level_order(node):
    q = deque()
    q.append(node)

    while q:
        node = q.popleft()
        print(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

level_order(A)
print("")

def search(node, target):
    if not node:
        return False

    if node.val == target:
        return True

    return search(node.left, target) or search(node.right, target)

print(search(A, 10))
print("")