def sort(inp):
    n = len(inp)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if inp[j] < inp[min_idx]:
                min_idx = j
        inp[i], inp[min_idx] = inp[min_idx], inp[i]
    return inp

def binary_search(inp, q):
    left = 0
    right = len(inp) - 1
    count = 0
    
    print(f"Searching for {q}")
    print(f"round|\tleft|\tright|\tmiddle|")
    
    while left <= right:
        count += 1
        mid = (left + right) // 2
        print(f"{count:>5}|\t{left:>4}|\t{right:>5}|\t{mid:>6}|")
        
        if inp[mid] == q:
            return [mid, count, left, right]
        elif inp[mid] < q:
            left = mid + 1
        else:
            right = mid - 1
    
    return [-1, count, left, right]

inp,q = input("Enter list of numbers: ").split('/')
inp = [int(i) for i in inp.split()]
q = [int(i) for i in q.split()]

inp = sort(inp)
print(f"Sorted list: ",end='')
print(*inp)

for i in range(len(q)):
    res = binary_search(inp, q[i])
    if res[0] == -1:
        print(f"Not found {q[i]} in the list")
    else:
        print(f"Found {q[i]} at index {res[0]}")
        print(f"[round/left/right] : {res[1]} {res[2]} {res[3]}")
    print()