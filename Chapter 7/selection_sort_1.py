arr = [5, 2, 9, 1, 5, 6]
print(arr)

def selection_sort(arr):
    for i in range(len(arr) - 1, 0, -1):
        largest = 0
        for j in range(1, i+1):
            if arr[j] > arr[largest]:
                largest = j
        arr[i], arr[largest] = arr[largest], arr[i]
    return arr

print("After sorted:",selection_sort(arr))