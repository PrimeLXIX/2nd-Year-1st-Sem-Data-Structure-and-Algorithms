def sort_positive_only(arr):
    positive_positions = []
    positive_values = []
    
    for i, num in enumerate(arr):
        if num >= 0:
            positive_positions.append(i)
            positive_values.append(num)
    
    n = len(positive_values)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if positive_values[j] > positive_values[j + 1]:
                positive_values[j], positive_values[j + 1] = positive_values[j + 1], positive_values[j]
                swapped = True
        if not swapped:
            break
    
    result = arr.copy()
    for i in range(len(positive_positions)):
        pos = positive_positions[i]
        val = positive_values[i]
        result[pos] = val
    
    return result

input_str = input("Enter Input : ")
nums_str = input_str.split()
nums = []
for num_str in nums_str:
    nums.append(int(num_str))

result = sort_positive_only(nums)

output = ""
for i in range(len(result)):
    output += str(result[i])
    if i < len(result) - 1:
        output += " "
print(output)