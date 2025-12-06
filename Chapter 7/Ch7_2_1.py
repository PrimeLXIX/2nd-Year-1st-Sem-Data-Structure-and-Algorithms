def sort_positive_only(arr):
    positive_values = []
    positive_positions = []

    for i in range(len(arr)):
        if arr[i] >= 0:
            positive_values.append(arr[i])
            positive_positions.append(i)

    n = len(positive_values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if positive_values[j] > positive_values[j + 1]:
                positive_values[j], positive_values[j + 1] = positive_values[j + 1], positive_values[j]
                swapped = True
        if not swapped:
            break

    result = []
    index = 0
    for k in range(len(arr)):
        if index < len(positive_positions) and k == positive_positions[index]:
            result.append(positive_values[index])
            index += 1
        else:
            result.append(arr[k])

    return result

num = input("Enter Input : ").split()
nums = []
for i in num:
    nums.append(int(i))

sorted_arr = sort_positive_only(nums)

for i in range(len(sorted_arr)):
    if i < len(sorted_arr) - 1:
        print(sorted_arr[i], end=" ")
    else:
        print(sorted_arr[i])
