def binary_search(arr, target):
    def search(L, R):
        if L > R:
            return False

        M = L + ((R - L) // 2)

        if arr[M] == target:
            return True
        elif target < arr[M]:
            return search(L, M - 1)
        else:
            return search(M + 1, R)

    return search(0, len(arr) - 1)


inp = input('Enter Input : ').split('/')
nums = inp[0].split()
arr = []
for i in nums:
    arr.append(int(i))
k = int(inp[1])

arr.sort()
print(binary_search(arr, k))