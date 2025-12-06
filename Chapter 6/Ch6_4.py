class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class AVL:
    def __init__(self):
        self.root = None

    def height(self, n):
        return n.height if n else 0

    def balance_factor(self, n):
        return self.height(n.left) - self.height(n.right) if n else 0

    def rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        x.height = 1 + max(self.height(x.left), self.height(x.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        return y

    def rotate_right(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        x.height = 1 + max(self.height(x.left), self.height(x.right))
        return x

    def insert(self, node, key):
        if not node:
            return Node(key)
        if key < node.value:
            node.left = self.insert(node.left, key)
        elif key > node.value:
            node.right = self.insert(node.right, key)
        else:
            return node

        node.height = 1 + max(self.height(node.left), self.height(node.right))
        bf = self.balance_factor(node)

        if bf > 1 and key < node.left.value:
            return self.rotate_right(node)
        if bf < -1 and key > node.right.value:
            return self.rotate_left(node)
        if bf > 1 and key > node.left.value:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        if bf < -1 and key < node.right.value:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def min_node(self, node):
        while node.left:
            node = node.left
        return node

    def delete(self, node, key):
        if not node:
            return None
        if key < node.value:
            node.left = self.delete(node.left, key)
        elif key > node.value:
            node.right = self.delete(node.right, key)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            temp = self.min_node(node.right)
            node.value = temp.value
            node.right = self.delete(node.right, temp.value)

        node.height = 1 + max(self.height(node.left), self.height(node.right))
        bf = self.balance_factor(node)

        if bf > 1 and self.balance_factor(node.left) >= 0:
            return self.rotate_right(node)
        if bf > 1 and self.balance_factor(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        if bf < -1 and self.balance_factor(node.right) <= 0:
            return self.rotate_left(node)
        if bf < -1 and self.balance_factor(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def remove_root(self):
        if not self.root:
            return None
        self.root = self.delete(self.root, self.root.value)
        return self.root

def show_levels(root):
    if not root:
        return
    height = root.height
    q = [root]
    for lvl in range(1, height + 1):
        next_q = []
        left_gap = 1 + ((1 << (height - lvl + 1)) - 1) * 2
        middle_gap = 1 + ((1 << (height - lvl + 2)) - 1) * 2

        line = " " * left_gap
        first = True
        for node in q:
            next_q.append(node.left if node else None)
            next_q.append(node.right if node else None)
            if node:
                if not first:
                    line += " " * (middle_gap - 1)
                first = False
                line += str(node.value)
                if node.value < 10:
                    line += " "
        print(line.rstrip())
        if all(n is None for n in next_q):
            break
        q = next_q

print(" *** AVL Tree ***")
tree = AVL()
nums = input("Enter numbers to insert: ").split()

for n in nums:
    tree.root = tree.insert(tree.root, int(n))

show_levels(tree.root)
print("------------------------------")

while tree.root:
    tree.remove_root()
    if tree.root:
        show_levels(tree.root)
        print("------------------------------")

print("===== End of program =====")