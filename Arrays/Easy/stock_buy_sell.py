
# Optimal approach
# Time Complexity: O(n)
# Space Complexity: O(1)

# def maxProfit(arr):
#     maxPro = 0
#     minPrice = float('inf')
#     for i in range(len(arr)):
#         minPrice = min(minPrice, arr[i])
#         maxPro = max(maxPro, arr[i] - minPrice)
#     return maxPro

# arr = [7, 1, 5, 3, 6, 4]
# maxPro = maxProfit(arr)
# print("Max profit is:", maxPro)



class Solution(object):
    def maxProfit(self, prices):
        minimum= prices[0]
        profit= 0
        
        for i in range(1, len(prices)):
            profit= max(profit, prices[i] - minimum)
            minimum= min(minimum, prices[i])
            
        return profit

obj= Solution()
prices = [7, 5, 3, 6, 4, 1]
max_profit = obj.maxProfit(prices)
print("Max profit is:", max_profit)
