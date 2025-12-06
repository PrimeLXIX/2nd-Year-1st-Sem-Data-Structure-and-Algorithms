def running_median(numbers):
    items = []
    for value in numbers:
        items.append(value)
        temp = items[:] 
        size = len(temp)

        for idx in range(1, size):
            element = temp[idx]
            k = idx - 1
            while k >= 0 and temp[k] > element:
                temp[k + 1] = temp[k]
                k -= 1
            temp[k + 1] = element

        if size % 2 == 0:
            mid_val = (temp[size // 2 - 1] + temp[size // 2]) / 2
        else:
            mid_val = temp[size // 2]

        print(f"list = {items} : median = {mid_val:.1f}")

user_input = input("Enter Input : ").split()

if user_input[0] == "EX":
    answer = "Insertion sort"
    print("Extra Question : What is a suitable sort algorithm?")
    print("   Your Answer : " + answer)
else:
    data_list = []
    for element in user_input:
        data_list.append(int(element))   
    running_median(data_list)