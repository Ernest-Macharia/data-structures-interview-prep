# Data Structure: Two Pointers

def moveZeroes(nums):
    last = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[i], nums[last] = nums[last], nums[i]
            last += 1

    return nums

print(moveZeroes([0,1,0,3,12]))
# Why: Swap non-zero elements forward.
# Time: O(n), Space: O(1)