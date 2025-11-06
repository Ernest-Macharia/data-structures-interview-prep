# hash map(Dictionary)

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i
    return []

print(two_sum([2,7,11,15], 9))
# Why: A hash map gives O(1) average lookup for complements.
# Time: O(n), Space: O(n)