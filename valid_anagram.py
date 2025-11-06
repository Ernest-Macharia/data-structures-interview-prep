#Data Structure: Hash Map or Sorting

def isAnagram(s, t):
    return sorted(s) == sorted(t)

print(isAnagram("anagram", "nagaram"))
#Why: Sorting both strings then compare.
#Time: O(n log n), Space: O(1)