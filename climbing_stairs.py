#Data Structure: Dynamic Programming (Array memoization)
def climb_stairs(n):
    if n <= 2:
        return n
    dp = [0] * (n+1)
    dp[1], dp[2] = 1, 2
    for i in range(3, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# Why: Each step depends on last two — like Fibonacci.
# Time: O(n), Space: O(n)