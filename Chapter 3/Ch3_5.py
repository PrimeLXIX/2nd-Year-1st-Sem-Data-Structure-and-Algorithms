class Node:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        result = ""
        current = self.head
        while current:
            result += str(current.data)
            if current.next:
                result += " -> "
            current = current.next
        return result

    def append(self, data):
        node = Node(data)
        if self.head:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        else:
            self.head = node

    def add_before(self, data):
        node = Node(data)
        if self.head:
            current = self.head
            node.next = current
            current.prev = node
            self.head = node
        else:
            self.head = node

def radix_sort(nums):
    max_value = max(map(abs, nums))
    rounds = 0
    digit = 1
    while max_value // digit > 0:
        rounds += 1
        print("------------------------------------------------------------")
        print(f"Round : {rounds}")
        buckets = [LinkedList() for _ in range(10)]
        for value in nums:
            index = (abs(value) // digit) % 10
            if buckets[index].head:
                if buckets[index].head.data < 0 and value > 0:
                    buckets[index].add_before(value)
                else:
                    buckets[index].append(value)
            else:
                buckets[index].append(value)
        for i in range(10):
            if buckets[i].head:
                output = ""
                current = buckets[i].head
                while current:
                    output += str(current.data) + " "
                    current = current.next
                print(f"{i} : {output}")
            else:
                print(f"{i} : ")
        nums = []
        for i in range(9, -1, -1):
            current = buckets[i].head
            while current:
                if current.data >= 0:
                    nums.append(current.data)
                current = current.next
        for j in range(10):
            current = buckets[j].head
            while current:
                if current.data < 0:
                    nums.append(current.data)
                current = current.next
        digit *= 10
    return nums, rounds

data = input("Enter Input : ").strip().split()
numbers = list(map(int, data))
orig = LinkedList()
for value in numbers:
    orig.append(value)
sorted_numbers, total_rounds = radix_sort(numbers)
print("------------------------------------------------------------")
print(f"{total_rounds} Time(s)")
print(f"Before Radix Sort : {orig}")
result = LinkedList()
for value in sorted_numbers:
    result.append(value)
print(f"After  Radix Sort : {result}")