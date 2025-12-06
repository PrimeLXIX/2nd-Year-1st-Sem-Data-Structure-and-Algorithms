def get_sorted_type(arr):
    all_same = True
    for i in range(1, len(arr)):
        if arr[i] != arr[0]:
            all_same = False
            break
    if all_same:
        return "Repdrome"

    has_duplicates = False
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] == arr[j]:
                has_duplicates = True
                break
        if has_duplicates:
            break

    is_ascending = True
    is_descending = True
    for i in range(1, len(arr)):
        if arr[i-1] > arr[i]:
            is_ascending = False
        if arr[i-1] < arr[i]:
            is_descending = False

    if is_ascending:
        if has_duplicates:
            return "Plaindrome"
        else:
            return "Metadrome"
    elif is_descending:
        if has_duplicates:
            return "Nialpdrome"
        else:
            return "Katadrome"
    else:
        return "Nondrome"

arr = list(input('Enter Input : '))
arr = [int(i) for i in arr]
print(get_sorted_type(arr))