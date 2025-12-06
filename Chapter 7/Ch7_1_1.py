def bubble_sort(arr):
    n = len(arr)
    for i in range(1, n):
        swapped = False
        moved = None
        for j in range(1, n - i + 1):
            if arr[j] < arr[j - 1]:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
                swapped = True
                moved = arr[j]

        if i == n - 1 or not swapped:
            label = "last"
        else:
            label = str(i)

        print(f"{label} step : {arr} move[{moved}]")

        if not swapped:
            break

num = input("Enter Input : ").split(" ")
nums = []
for i in num:
    i = int(i)
    nums.append(i)

bubble_sort(nums)
    