def bubble_sort(arr):
    n = len(arr)
    count = 0
    count1 = 0
    for i in range(0, n):
        swapped = False
        moved = None
        print("")
        print(f"Round {i+1}")
        for j in range(1, n - i):
            count1 += 1
            if arr[j] < arr[j - 1]:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
                count += 1
                print(arr[j], arr[j - 1])
                swapped = True

        if not swapped:
            print(f"Finish sorting")

        print(f"{arr}")

        if not swapped:
            break
    print("")
    print(" *** Bubble Sort ***")
    print(f"Total Comparisons: {count1}")
    print(f"Total Swap: {count}")
    print(f"Final Sort: {arr}")

num = input("Enter Input : ").split(" ")
nums = []
for i in num:
    i = int(i)
    nums.append(i)

bubble_sort(nums)
