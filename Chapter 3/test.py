class Node:
    def __init__(self, data):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

def traverse(self):
    current = self.head
    while current:
        print(current.data, end="->")
        current = current.next
    print("None")

def insert_at_beginning(self, data):
    new_node = Node(data)
    new_node.next = self.head
    self.head = new_node

def insert_at_end(self, data):
    new_node = Node(data)
    if not self.head:
        self.head = new_node
        return
    current = self.head
    while current.next:
        current = current.next
    current.next = new_node

def insert_at_position(self, data, pos):
    if pos == 0:
        self.insert_at_beginning(data)
        return
    new_node = Node(data)
    current = self.head
    for i in range(pos - 1):
        if not current:
            print("Position out of range")
            return
        current = current.next
    new_node.next = current.next
    current.next = new_node