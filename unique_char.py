# data structure: hash map(disctionary)
def unique_character(s):
    from collections import Counter
    count = Counter(s)
    for i, c in enumerate(s):
        if count[c] == 1:
            return i
    return -1

def unique_characters(s: str) -> int:
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for i, ch in enumerate(s):
        if count[ch] == 1:
            return i
    return -1


print(unique_character("loveleetcode"))
# Why: Frequency counting + first unique index check
# Time: O(n), Space: O(n)