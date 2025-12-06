def get_sorted_type(arr):
    if len(set(arr)) == 1:
        return "Repdrome"

    is_ascending = True
    is_descending = True
    has_duplicates = len(set(arr)) < len(arr)
    for i in range(1, len(arr)):
        if arr[i-1] > arr[i]:
            is_ascending = False
        if arr[i-1] < arr[i]:
            is_descending = False

    if is_ascending:
        return "Plaindrome" if has_duplicates else "Metadrome"
    elif is_descending:
        return "Nialpdrome" if has_duplicates else "Katadrome"
    else:
        return "Nondrome"

arr = list(input('Enter Input : '))
arr = [int(i) for i in arr]
print(get_sorted_type(arr))