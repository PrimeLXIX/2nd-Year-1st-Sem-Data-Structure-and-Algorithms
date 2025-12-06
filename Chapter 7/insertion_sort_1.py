arr = [5, 2, 9, 1, 5, 6]
print(arr)

def insertion_sort(arr):
    for i in range(len(arr)-1):
        new_item = arr[i+1]
        position = i+1
        for j in range(i+1, 0, -1):
            if new_item < arr[j-1]:
                arr[j-1], arr[j] = arr[j], arr[j-1]
                position = j-1
        arr[position] = new_item
    return arr

print(insertion_sort(arr))