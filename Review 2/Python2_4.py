def three_sum(nums):
    nums.sort()
    result = []
    length = len(nums)
    
    for i in range(length - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
            
        left = i + 1
        right = length - 1
        
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    return result

print("Enter Your List : ", end="")
lst = list(map(int, input().split()))

if len(lst) < 3:
    print("Array Input Length Must More Than 2")
else:
    result = three_sum(lst)
    print(result)