# maximum product subarray
# Optima Approach
# Time complexity: O(n)
# Space complexity: O(1)

class Solution(object):
    def maxProduct(self, nums):
        pre=1
        suffix= 1
        n= len(nums)
        ans= float('-inf')
        
        for i in range (n):
            if pre == 0:
                pre= 1
            if suffix == 0 :
                suffix= 1
            pre *= nums[i]
            suffix *= nums[n - i - 1]
            ans= max(ans, max(pre, suffix))
        
        return ans

obj= Solution()
arr = [1, 2, -3, 0, -4, -5]
result= obj.maxProduct(arr)
print(result)