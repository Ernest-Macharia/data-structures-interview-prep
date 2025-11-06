#Data Structure: Array

def plusOne(digits):
    for i in range(len(digits)-1, -1, -1):
        if digits[i] == 9:
            digits[i] = 0
        else:
            digits[i] += 1
            return digits
    return [1] + digits


#Why: Manipulate digits like manual addition.
#Time: O(n), Space: O(1)