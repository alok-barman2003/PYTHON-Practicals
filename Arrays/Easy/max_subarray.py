# Better approach
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# import sys

# def maxSubarraySum(arr, n):
#     maxi = -sys.maxsize - 1 # maximum sum

#     for i in range(n):
#         sum = 0
#         for j in range(i, n):
#             # current subarray = arr[i.....j]

#             #add the current element arr[j]
#             # to the sum i.e. sum of arr[i...j-1]
#             sum += arr[j]

#             maxi = max(maxi, sum) # getting the maximum

#     return maxi

# arr = [ -2, 1, -3, 4, -1, 2, 1, -5, 4]
# n = len(arr)
# maxSum = maxSubarraySum(arr, n)
# print("The maximum subarray sum is:", maxSum)

#---------------------------------------------------------------------------------------------------------------------

# Optimal approach
# Time Complexity: O(n)
# Space Complexity: O(1)
# Kadane's Algorithm

# class Solution(object):
#     def maxSubArray(self, nums):
#         import sys
#         ans_start, ans_end= -1, -1
#         maxi= -sys.maxsize - 1
#         if sum == 0:
#             start= i
#         sum= 0
        
#         for i in range (len(nums)):
#             sum += nums[i]
            
#             maxi = max(maxi, sum)
            
            
#             if sum < 0:
#                 sum= 0
#         return maxi


class Solution(object):
    def maxSubArray(self, nums):
        import sys
        ans_start, ans_end = 0, 0
        maxi = -sys.maxsize - 1
        
        current_sum = 0
        start = 0  # start index for current subarray
        
        for i in range(len(nums)):
            current_sum += nums[i]
            
            # Update maximum and store the subarray indices
            if current_sum > maxi:
                maxi = current_sum
                ans_start, ans_end = start, i
            
            # If sum goes negative, reset for a new subarray
            if current_sum < 0:
                current_sum = 0
                start = i + 1
        
        # Return both the max sum and the actual subarray
        return maxi, nums[ans_start:ans_end+1]



obj= Solution()
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print("The maximum subarray sum is:", obj.maxSubArray(nums))                