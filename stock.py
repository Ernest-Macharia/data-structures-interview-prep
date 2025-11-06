# Data Structure: Variables (track min/max)

def maxProfit(prices):
    min_price, max_profit = float('inf'), 0
    for p in prices:
        min_price = min(min_price, p)
        max_profit = max(max_profit, p - min_price)
    return max_profit

print(maxProfit([7,1,5,3,6,4]))

# Why: Single scan, store min so far.
# 
# Time: O(n), Space: O(1)