# Subarray sum equal k
# Time complexity: O(n)
# Space complexity: O(1)

class Solution(object):
    def subarraySum(self, nums, k):
        from collections import defaultdict
        presum= 0
        cnt= 0
        mpp= defaultdict(int)
        mpp[0]= 1
        
        for i in range(len(nums)):
            presum += nums[i]
            
            remove= presum - k
            
            cnt += mpp[remove]
            
            mpp[presum] += 1
            
        return cnt

obj= Solution()
arr= [1, 2, 3, -3, 1, 1, 1, 4, 2, -3]
result= obj.subarraySum(arr,3)
print('the no of count is: ',result)
            