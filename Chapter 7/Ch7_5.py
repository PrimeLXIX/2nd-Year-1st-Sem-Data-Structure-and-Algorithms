print(" *** Quick sort ***")
arr = list(map(int, input("Enter a sequence of integers : ").split()))

def quick_sort(arr, pivot_type):
    comparisons = [0]

    def partition(a, low, high):
        comparisons[0] += (high - low - 1)

        if pivot_type == "first":
            pivot = a[low]
        elif pivot_type == "last":
            a[low], a[high-1] = a[high-1], a[low]
            pivot = a[low]
        elif pivot_type == "middle":
            mid = low + (high - low - 1) // 2
            a[low], a[mid] = a[mid], a[low]
            pivot = a[low]

        i = low + 1
        for j in range(low+1, high):
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        a[low], a[i-1] = a[i-1], a[low]
        return i-1

    def quick(a, low, high):
        if low < high:
            p = partition(a, low, high)
            quick(a, low, p)
            quick(a, p+1, high)

    quick(arr[:], 0, len(arr))
    return comparisons[0]

c1 = quick_sort(arr, "first")
c2 = quick_sort(arr, "last")
c3 = quick_sort(arr, "middle")

print("\nNumber of comparisons for each pivot strategy:")
print(f"First Pivot: {c1} comparisons")
print(f"Last Pivot: {c2} comparisons")
print(f"Middle Pivot: {c3} comparisons")
print("===== End of program =====")