class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.data)

class ExpressionTree:
    def __init__(self):
        self.root = None

    def buildTree(self, postfix):
        stack = []
        operators = set("+-*/")

        for ch in postfix:
            if ch not in operators:   
                stack.append(Node(ch))
            else:  
                right = stack.pop()
                left = stack.pop()
                node = Node(ch)
                node.left = left
                node.right = right
                stack.append(node)

        self.root = stack[-1]
        return self.root

    def printTree90(self, node, level=0):
        if node:
            self.printTree90(node.right, level + 1)
            print("     " * level, node)  
            self.printTree90(node.left, level + 1)

    def toInfix(self, node):
        if node:
            if node.left and node.right:
                return "(" + self.toInfix(node.left) + node.data + self.toInfix(node.right) + ")"
            return str(node.data)
        return ""

    def toPrefix(self, node):
        if node:
            return str(node.data) + self.toPrefix(node.left) + self.toPrefix(node.right)
        return ""

exp = input("Enter Postfix : ").strip()
T = ExpressionTree()
root = T.buildTree(exp)

print("Tree :")
T.printTree90(root)
print("--------------------------------------------------")
print("Infix :", T.toInfix(root))
print("Prefix :", T.toPrefix(root))