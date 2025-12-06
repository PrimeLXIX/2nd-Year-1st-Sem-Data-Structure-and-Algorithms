class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        """Insert at the end of the list"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def insert_head(self, data):
        """Insert at the beginning"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def delete(self, data):
        """Delete first occurrence of value"""
        temp = self.head
        if not temp:
            return
        if temp.data == data:
            self.head = temp.next
            return
        prev = None
        while temp and temp.data != data:
            prev = temp
            temp = temp.next
        if temp:
            prev.next = temp.next

    def print_list(self):
        """Print linked list"""
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

ll = LinkedList()
commands = input("Enter Commands: ").split()

i = 0
while i < len(commands):
    cmd = commands[i]

    if cmd == "append":
        ll.append(commands[i+1])   
        i += 2
    elif cmd == "insert_head":
        ll.insert_head(commands[i+1])  
        i += 2
    elif cmd == "delete":
        ll.delete(commands[i+1])     
        i += 2
    elif cmd == "print":
        ll.print_list()
        i += 1
    else:
        i += 1
