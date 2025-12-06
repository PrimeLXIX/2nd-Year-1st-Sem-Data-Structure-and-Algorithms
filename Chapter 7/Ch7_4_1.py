def median(arr):
    items = []
    for value in arr:
        items.append(value)
        temp = items[:]
        size = len(temp)

        for i in range(1, size):
            element = temp[i]
            k = i - 1
            while k >= 0 and temp[k] > element:
                temp[k+1] = temp[k]
                k -= 1
            temp[k+1] = element

        if size % 2  == 0:
            mid_val = (temp[size // 2 - 1] + temp[size // 2]) / 2
        else:
            mid_val = temp[size // 2]

        print(f"list = {items} : median = {mid_val:.1f}")

num = input("Enter Input : ").split()
nums = []
for i in num:
    nums.append(int(i))

median(nums)