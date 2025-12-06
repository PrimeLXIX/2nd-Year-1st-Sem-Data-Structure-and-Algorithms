def find_greater_value(arr, targets):
    arr.sort()
    results = []
    for t in targets:
        found = False
        for num in arr:
            if num > t:
                results.append(num)
                found = True
                break
        if not found:
            results.append("No First Greater Value")
    return results

inp = input("Enter Input : ").split("/")

arr_str = inp[0].split(" ")
target_str = inp[1].split(" ")

arr = []
for x in arr_str:
    arr.append(int(x))

targets = []
for x in target_str:
    targets.append(int(x))

results = find_greater_value(arr, targets)

for r in results:
    print(r)