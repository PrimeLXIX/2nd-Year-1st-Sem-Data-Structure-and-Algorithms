num = input().split()
nums = []
for i in num:
    nums.append(int(i))

def quick_sort(arr, left, right):
    if left + 1 == right:
        if arr[left] > arr[right]:
            arr[left], arr[right] = arr[right], arr[left]
        return
    pivot = arr[right]
    if left < right:
        i = left
        j = right - 1

        while i < j:
            while i < right and arr[i] < pivot:
                i += 1
            while j > left and arr[j] > pivot:
                j -= 1
            if i < j:
                arr[i], arr[j] = arr[j], arr[i]
    
        arr[i], arr[right] = arr[right], arr[i]
        print("arr :", arr)
        print("pivot :", pivot)
        quick_sort(arr, left, i-1)
        quick_sort(arr, i+1, right)

quick_sort(nums, 0, len(nums) - 1)
print("Sorted :",nums)

 