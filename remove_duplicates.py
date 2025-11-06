#Data Structure: Two Pointers

def removeDuplicates(nums):
    if not nums: return 0
    i = 0
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]
    return i + 1

print(removeDuplicates([0,0,1,1,1,2,2,3,3,4]))

# Why: In-place pointer manipulation avoids extra memory.
# Time: O(n), Space: O(1)