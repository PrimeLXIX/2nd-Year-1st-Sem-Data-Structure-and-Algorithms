class Data:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __str__(self):
        return "({0}, {1})".format(self.key, self.value)

class hash:
    def __init__(self, size, max_collision):
        self.size = size
        self.max_collision = max_collision
        self.table = [None] * size
        self.full_printed = False  

    def get_hash(self, key):
        total = 0
        for ch in key:
            total += ord(ch)
        return total % self.size

    def insert(self, data):
        index = self.get_hash(data.key)

        if all(self.table):
            if not self.full_printed:
                print("This table is full !!!!!!")
                self.full_printed = True
            return

        for i in range(self.max_collision):
            new_index = (index + i * i) % self.size
            if self.table[new_index] is None:
                self.table[new_index] = data
                self.print_table()
                return
            else:
                print(f"collision number {i+1} at {new_index}")

        print("Max of collisionChain")
        self.print_table()

    def print_table(self):
        for i in range(self.size):
            print(f"#{i+1}\t{self.table[i]}")
        print("---------------------------")

print(" ***** Fun with hashing *****")
inp = input("Enter Input : ").split("/")
left = inp[0].split()
right = inp[1].split(",")

size = int(left[0])
max_col = int(left[1])

h = hash(size, max_col)

for item in right:
    key, value = item.split()
    d = Data(key, value)
    h.insert(d)
