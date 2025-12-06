class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.previous = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0  

    def __str__(self):
        if self.isEmpty():
            return ""
        values = []
        curr = self.head
        while curr:
            values.append(str(curr.data))
            curr = curr.next
        return "->".join(values)

    def str_reverse(self):
        if self.isEmpty():
            return ""
        values = []
        curr = self.tail
        while curr:
            values.append(str(curr.data))
            curr = curr.previous
        return "->".join(values)

    def isEmpty(self):
        return self.size == 0

    def append(self, data):
        new_node = Node(data)
        if self.isEmpty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.previous = self.tail
            self.tail = new_node
        self.size += 1

    def insert_head(self, data):
        new_node = Node(data)
        if self.isEmpty():
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.previous = new_node
            self.head = new_node
        self.size += 1

    def insert(self, index, data):
        if index < 0 or index > self.size:
            print("Data cannot be added")
            return

        print(f"index = {index} and data = {data}")
        
        if index == 0:
            self.insert_head(data)
            return
        if index == self.size:  
            self.append(data)
            return

        new_node = Node(data)
        curr = self.head
        pos = 0
        while pos < index:
            curr = curr.next
            pos += 1

        prev_node = curr.previous
        prev_node.next = new_node
        new_node.previous = prev_node
        new_node.next = curr
        curr.previous = new_node
        self.size += 1

    def remove(self, data):
        if self.isEmpty():
            print("Not Found!")
            return

        curr = self.head
        index = 0
        while curr and curr.data != data:
            curr = curr.next
            index += 1

        if not curr:  
            print("Not Found!")
            return

        if curr == self.head:
            self.head = curr.next
            if self.head:
                self.head.previous = None
            else:
                self.tail = None
        elif curr == self.tail:
            self.tail = curr.previous
            self.tail.next = None
        else:
            curr.previous.next = curr.next
            curr.next.previous = curr.previous

        self.size -= 1
        print(f"removed : {data} from index : {index}")

dll = DoublyLinkedList()
commands = input("Enter Input : ").split(",")

for cmd in commands:
    cmd = cmd.strip()
    if cmd.startswith("A "):  
        data = cmd.split()[1]
        dll.append(data)
    elif cmd.startswith("Ab "):
        data = cmd.split()[1]
        dll.insert_head(data)
    elif cmd.startswith("I "):  
        parts = cmd.split()[1].split(":")
        index = int(parts[0])
        data = parts[1]
        dll.insert(index, data)
    elif cmd.startswith("R "):  
        data = cmd.split()[1]
        dll.remove(data)

    print("linked list :", dll)
    print("reverse :", dll.str_reverse())