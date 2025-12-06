arr = [5, 2, 9, 1, 5, 6]
print(arr)

def bubble_sort(arr):
    flag = False
    n = len(arr)
    for i in range(n-1, 0, -1):
        for j in range(i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                flag = True
        if not flag:
            break
    return arr

print("Sorted array:",bubble_sort(arr))