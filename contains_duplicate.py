#Data Structure: Set

def containsDuplicate(nums):
    return len(nums) != len(set(nums))

print(containsDuplicate([1,2,3,1]))
#Why: Sets remove duplicates automatically.
#Time: O(n), Space: O(n)