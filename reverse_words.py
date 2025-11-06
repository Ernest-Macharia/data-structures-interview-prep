# Data Structure: Array (list of words)
def reverseWords(s):
    return " ".join(reversed(s.split()))

print(reverseWords("the sky is blue"))

# Why: Split turns string → list (easy to reverse).
# Time: O(n), Space: O(n)