#Data Structure: Math formula or Set

def missingNumber(nums):
    n = len(nums)
    return n*(n+1)//2 - sum(nums)

print(missingNumber([3,0,1]))
#Why: Use sum formula to find missing element.
#Time: O(n), Space: O(1)