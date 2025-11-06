#Data Structure: Set

def intersection(nums1, nums2):
    return list(set(nums1) & set(nums2))


#Why: Set intersection is O(n).
#Time: O(n), Space: O(n