# Data Structure: Stack (List used as stack)
def is_valid(s):
    stack = []
    mapping = {')':'(', '}':'{', ']':'['}
    for c in s:
        if c in mapping:
            if not stack or stack.pop() != mapping[c]:
                return False
        else:
            stack.append(c)
    return not stack

print(is_valid("()"))

# Why: Stack tracks open brackets in LIFO order.
# Time: O(n), Space: O(n)