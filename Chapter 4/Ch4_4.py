def display_rods(A, B, C):
    height = num_disks
    
    def get_disk(rod, level):
        if level < len(rod):
            return str(rod[level])
        return '|'
    
    for level in range(height, -1, -1):
        print(get_disk(A, level), "" ,get_disk(B, level), "" ,get_disk(C, level))

def hanoi(n, source, target, auxiliary, A, B, C):
    if n == 1:
        disk = source.pop()
        target.append(disk)
        print(f"move {disk} from  {get_name(source, A, B, C)} to {get_name(target, A, B, C)}")
        display_rods(A, B, C)
        return
    hanoi(n-1, source, auxiliary, target, A, B, C)
    hanoi(1, source, target, auxiliary, A, B, C)
    hanoi(n-1, auxiliary, target, source, A, B, C)

def get_name(rod, A, B, C):
    if rod is A:
        return 'A'
    elif rod is B:
        return 'B'
    elif rod is C:
        return 'C'

print("Enter Input :", end=" ")
num_disks = int(input())
A = list(range(num_disks, 0, -1))
B = []
C = []
display_rods(A, B, C)
hanoi(num_disks, A, C, B, A, B, C)