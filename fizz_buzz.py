# Data Structure: Array (result list)

def fizzBuzz(n):
    res = []
    for i in range(1, n+1):
        if i % 15 == 0: res.append("FizzBuzz")
        elif i % 3 == 0: res.append("Fizz")
        elif i % 5 == 0: res.append("Buzz")
        else: res.append(str(i))
    return res
print(fizzBuzz(15))

# Why: Store results in list for output.
# Time: O(n), Space: O(n)