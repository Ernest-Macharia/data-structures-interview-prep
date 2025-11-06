# Data Structure: String manipulation
def is_palindrome(s):
    s = ''.join(filter(str.isalnum, s)).lower()
    return s == s[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("madam"))

#Why: Filter & reverse check directly.
# Time: O(n), Space: O(n)